import requests
import config

ARBEITNOW_URL = "https://www.arbeitnow.com/api/job-board-api"
JOBICY_URL = "https://jobicy.com/api/v2/remote-jobs"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (Chrome/120.0.0.0 Safari/537.36)"
    ),
    "Accept": "application/json",
}


def fetch_json(url, params=None):
    response = requests.get(url, headers=HEADERS, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def _potriveste(keyword, *texte):
    keyword = keyword.lower()
    return any(keyword in t.lower() for t in texte if t)


def _scrape_arbeitnow(keyword):
    """Sursa 1: Arbeitnow (Europa / remote)."""
    try:
        raspuns = fetch_json(ARBEITNOW_URL)
    except (requests.RequestException, ValueError) as e:
        print(f"  [Arbeitnow] Eroare: {e}")
        return []

    joburi = []
    for item in raspuns.get("data", []):
        titlu = item.get("title", "")
        companie = item.get("company_name", "")
        tags = " ".join(item.get("tags", []))
        if not _potriveste(keyword, titlu, tags):
            continue
        joburi.append({
            "titlu": titlu,
            "companie": companie,
            "locatie": item.get("location") or ("Remote" if item.get("remote") else "Nespecificat"),
            "salariu": "Nespecificat",
            "sursa": "Arbeitnow",
        })
    print(f"  [Arbeitnow] {len(joburi)} joburi potrivite")
    return joburi


def _format_salariu_jobicy(item):
    salariu_min = item.get("salaryMin")
    salariu_max = item.get("salaryMax")
    moneda = item.get("salaryCurrency", "")
    if salariu_min and salariu_max:
        return f"{salariu_min:,} - {salariu_max:,} {moneda}".strip()
    if salariu_min:
        return f"{salariu_min:,}+ {moneda}".strip()
    return "Nespecificat"


def _scrape_jobicy(keyword):
    """Sursa 2: Jobicy (remote, cu date de salariu)."""
    try:
        raspuns = fetch_json(JOBICY_URL, params={"count": 50})
    except (requests.RequestException, ValueError) as e:
        print(f"  [Jobicy] Eroare: {e}")
        return []

    joburi = []
    for item in raspuns.get("jobs", []):
        titlu = item.get("jobTitle", "")
        companie = item.get("companyName", "")
        industrii = " ".join(item.get("jobIndustry", []) or [])
        if not _potriveste(keyword, titlu, industrii):
            continue
        joburi.append({
            "titlu": titlu,
            "companie": companie,
            "locatie": item.get("jobGeo") or "Remote",
            "salariu": _format_salariu_jobicy(item),
            "sursa": "Jobicy",
        })
    print(f"  [Jobicy] {len(joburi)} joburi potrivite")
    return joburi


def scrape_jobs():
    print(f"[JOBS] Caut joburi cu cuvantul cheie '{config.KEYWORD}' pe mai multe surse...")

    toate = []
    toate += _scrape_arbeitnow(config.KEYWORD)
    toate += _scrape_jobicy(config.KEYWORD)
    vazute = set()
    joburi = []
    for job in toate:
        cheie = (job["titlu"].strip().lower(), job["companie"].strip().lower())
        if cheie in vazute:
            continue
        vazute.add(cheie)
        joburi.append(job)
        print(f"  → [{job['sursa']}] {job['titlu']} | {job['companie']} | {job['locatie']} | {job['salariu']}")

    print(f"[JOBS] Am gasit {len(joburi)} joburi unice care se potrivesc (din {len(toate)} rezultate brute).")
    return joburi