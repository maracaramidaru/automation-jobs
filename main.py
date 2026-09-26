
import scraper
import database
import alerts
import notifier

def run_cycle():
    print("\n" + "-" * 50)
    print("[MAIN] Pornesc verificarea...")
    joburi_gasite = scraper.scrape_jobs()
    joburi_noi = alerts.check_new_jobs(joburi_gasite)
    for job in joburi_gasite:
        database.save_job(job)
    notifier.notify(joburi_noi)
    print("[MAIN] Ciclu terminat!")
    print("-" * 50 + "\n")

if __name__ == "__main__":
    print("[MAIN] Smart Automation Assistant pornit!")
    database.init_db()
    run_cycle()