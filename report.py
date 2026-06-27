def print_report(summary):
    print("\n" + "=" * 60)
    print("                    DevZxReport")
    print("=" * 60)

    print(f"{'Target':<18}: {summary['target']}")
    print(f"{'HTTPS':<18}: {summary['https']}")
    print(f"{'Security Header':<18}: {summary['headers']}/6")
    print(f"{'Cookie Score':<18}: {summary['cookies']}")
    print(f"{'WAF':<18}: {summary['waf']}")
    print(f"{'SSL':<18}: {summary['ssl']}")

    print("-" * 60)

    score = 100

    score -= (6 - summary["headers"]) * 5

    if summary["cookies"] == "0/0":
        score -= 5

    if summary["ssl"] == "Tidak Valid":
        score -= 20

    if score < 0:
        score = 0

    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    print(f"{'Security Score':<18}: {score}/100")
    print(f"{'Grade':<18}: {grade}")

    print("=" * 60)
    print("              Powered By DevZxReport")
    print("=" * 60)