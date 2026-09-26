from apscheduler.schedulers.blocking import BlockingScheduler
import config
import main
import database

def start_scheduler():
    scheduler = BlockingScheduler()
    scheduler.add_job(
        main.run_cycle,
        "interval",
        minutes=config.CHECK_INTERVAL_MINUTES
    )
    print(f"[SCHEDULER] Verific la fiecare {config.CHECK_INTERVAL_MINUTES} minute.")
    print("[SCHEDULER] Apasa Ctrl+C ca sa opresti.\n")
    scheduler.start()

if __name__ == "__main__":
    database.init_db()
    main.run_cycle()
    start_scheduler()