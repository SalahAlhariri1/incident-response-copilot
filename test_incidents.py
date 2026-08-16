from app import analyze_incident

tests = [
    ("Production server CPU is at 99%.", "high_cpu.txt"),
    ("Customers cannot checkout because the database is unavailable.", "database_outage.txt"),
    ("Errors increased immediately after a new deployment.", "deployment_rollback.txt"),
    ("Suspicious login detected from an unknown IP.", "auth_security.txt"),
    ("Multiple failed login attempts against an admin account.", "auth_security.txt"),
    ("Users report extremely slow network connections.", "network_latency.txt"),
    ("API latency increased significantly across production.", "network_latency.txt"),
    ("Production server memory usage is 97% and CPU is elevated.", "high_cpu.txt"),
    ("Checkout is failing because database CPU reached 98%.", "database_outage.txt"),
    ("Users are unable to authenticate into their accounts.", "auth_security.txt"),
]

correct = 0
total_time = 0

for number, (incident, expected) in enumerate(tests, start=1):

    print(f"\nTEST {number}")
    print(f"Incident: {incident}")

    result = analyze_incident(incident)

    actual = result["runbook_source"]
    response_time = result["response_time_seconds"]

    is_correct = actual == expected

    if is_correct:
        correct += 1

    total_time += response_time

    print(f"Expected: {expected}")
    print(f"Actual:   {actual}")
    print(f"Correct:  {'YES' if is_correct else 'NO'}")
    print(f"Time:     {response_time}s")


accuracy = (correct / len(tests)) * 100
average_time = total_time / len(tests)

print("\n==============================")
print("FINAL RESULTS")
print("==============================")
print(f"Runbook Accuracy: {correct}/10 ({accuracy:.0f}%)")
print(f"Average Response Time: {average_time:.2f}s")