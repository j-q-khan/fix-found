"""Read-only channel analytics for the last N days (default 90): totals, countries, age/gender,
devices, top videos, median views per video, and 30-day blocks. For sponsor rate cards.

Uses its own token (.secrets/youtube_analytics_token.json, scope yt-analytics.readonly), never the
upload token. The YouTube Analytics API has its own quota: this costs no upload units.

    python toolchain/analytics90.py [--days 90] [--out path.json]
"""
import argparse, datetime, json, pathlib, statistics, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCOPES = ["https://www.googleapis.com/auth/yt-analytics.readonly"]


def client():
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build

    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))["youtube"]
    tok = ROOT / ".secrets/youtube_analytics_token.json"
    creds = Credentials.from_authorized_user_file(str(tok), SCOPES) if tok.exists() else None
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except Exception:
            creds = None
    if not creds or not creds.valid:
        print("Sign in: " + cfg.get("signin_hint", ""), flush=True)
        creds = InstalledAppFlow.from_client_secrets_file(str(ROOT / cfg["client_secret"]), SCOPES).run_local_server(
            port=0, prompt="select_account consent")
        tok.parent.mkdir(exist_ok=True)
        tok.write_text(creds.to_json(), encoding="utf-8")
    return build("youtubeAnalytics", "v2", credentials=creds)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=90)
    ap.add_argument("--out", help="save the raw results as JSON")
    a = ap.parse_args()
    end = datetime.date.today() - datetime.timedelta(days=2)   # analytics lag about two days
    start = end - datetime.timedelta(days=a.days - 1)
    ya = client()

    def q(**kw):
        r = ya.reports().query(ids="channel==MINE", startDate=str(start), endDate=str(end), **kw).execute()
        return r.get("rows", [])

    t = q(metrics="views,estimatedMinutesWatched,averageViewDuration,subscribersGained,subscribersLost,likes")[0]
    countries = q(metrics="views", dimensions="country", sort="-views", maxResults=10)
    agegender = q(metrics="viewerPercentage", dimensions="ageGroup,gender")
    devices = q(metrics="views", dimensions="deviceType", sort="-views")
    vids = q(metrics="views,estimatedMinutesWatched", dimensions="video", sort="-views", maxResults=200)
    daily = q(metrics="views,subscribersGained", dimensions="day", sort="day")
    v = [r[1] for r in vids]
    out = {"window": [str(start), str(end)],
           "totals": dict(zip(["views", "minutes", "avg_view_s", "subs_gained", "subs_lost", "likes"], t)),
           "countries": countries, "age_gender": agegender, "devices": devices, "top_videos": vids[:15],
           "per_video_top200": {"n": len(v), "median": statistics.median(v) if v else 0,
                                "p75": statistics.quantiles(v, n=4)[2] if len(v) > 3 else None},
           "daily": daily}

    T = out["totals"]
    print(f"{start} to {end}")
    print(f"views {T['views']:,} | watch hours {T['minutes'] / 60:,.0f} | avg view {T['avg_view_s']} s | "
          f"subs +{T['subs_gained']} -{T['subs_lost']} | likes {T['likes']}")
    tv = T["views"] or 1
    print("countries: " + ", ".join(f"{c} {n / tv:.0%}" for c, n in countries))
    print("devices: " + ", ".join(f"{d.lower()} {n / tv:.0%}" for d, n in devices))
    ages = {}
    for age, _, pct in agegender:
        ages[age] = ages.get(age, 0) + pct
    male = sum(p for _, g, p in agegender if g == "male")
    print("ages: " + ", ".join(f"{k[3:]} {p:.0f}%" for k, p in ages.items()) + f" | male {male:.0f}%")
    pv = out["per_video_top200"]
    print(f"per video (top {pv['n']}): median {pv['median']:.0f}, p75 {pv['p75'] or 0:.0f}")
    for i in range(0, len(daily), 30):
        b = daily[i:i + 30]
        print(f"  {b[0][0]} to {b[-1][0]}: {sum(r[1] for r in b):,} views, +{sum(r[2] for r in b)} subs")
    if a.out:
        pathlib.Path(a.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
        print("saved", a.out)


if __name__ == "__main__":
    sys.exit(main())
