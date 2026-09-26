def notify_console(joburi_noi):
    if not joburi_noi:
        print("[NOTIFIER] Nicio noutate.")
        return
    print("\n" + "=" * 50)
    print(f"  JOBURI NOI GASITE: {len(joburi_noi)}")
    print("=" * 50)
    for job in joburi_noi:
        print(f"  Titlu:    {job['titlu']}")
        print(f"  Companie: {job['companie']}")
        print(f"  Locatie:  {job['locatie']}")
        print(f"  Salariu:  {job['salariu']}")
        print("  " + "-" * 40)
    print("=" * 50 + "\n")

def notify(joburi_noi):
    notify_console(joburi_noi)