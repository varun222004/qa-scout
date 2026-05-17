from colorama import init, Fore
from scanner import run_scan
from testcase_gen import generate_test_cases
from reporter import (
    print_banner,
    print_scan_report,
    print_test_cases,
    save_json_report,
    save_csv_test_cases,
    print_footer
)

init(autoreset=True)


def main():
    print_banner()

    url = input(Fore.WHITE + "  Enter URL to scan: ").strip()
    if not url.startswith('http'):
        url = 'https://' + url
    print()

    print(Fore.YELLOW + "  >> Running scan...")
    scan_result = run_scan(url)

    if not scan_result:
        print(Fore.RED + "  ✖ Scan failed. Check the URL and try again.")
        return

    print(Fore.YELLOW + "  >> Generating test cases...")
    test_cases = generate_test_cases(scan_result)

    print_scan_report(scan_result)
    print_test_cases(test_cases)

    report_file = save_json_report(scan_result)
    tc_file = save_csv_test_cases(test_cases, url)

    print_footer(report_file, tc_file)


if __name__ == "__main__":
    main()