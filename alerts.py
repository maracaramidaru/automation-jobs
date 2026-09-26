import database
def check_new_jobs(joburi_gasite):
    print("[ALERTS] Verific joburi noi...")
    joburi_noi = []
    for job in joburi_gasite:
        if not database.job_exists(job["titlu"], job["companie"]):
            joburi_noi.append(job)
            print(f"  [ALERTS] Job nou: {job['titlu']} la {job['companie']}")
    print(f"[ALERTS] {len(joburi_noi)} joburi noi din {len(joburi_gasite)} gasite")
    return joburi_noi