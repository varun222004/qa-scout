import json
import csv
from datetime import datetime
from colorama import init, Fore
from pathlib import Path

init(autoreset=True)

REPORTS_DIR = Path("reports")


def print_banner():
    print(Fore.CYAN + """
  ██████╗  █████╗     ███████╗ ██████╗ ██████╗ ██╗   ██╗████████╗
██╔═══██╗██╔══██╗    ██╔════╝██╔════╝██╔═══██╗██║   ██║╚══██╔══╝
██║   ██║███████║    ███████╗██║     ██║   ██║██║   ██║   ██║   
██║▄▄ ██║██╔══██║    ╚════██║██║     ██║   ██║██║   ██║   ██║   
╚██████╔╝██║  ██║    ███████║╚██████╗╚██████╔╝╚██████╔╝   ██║   
 ╚══▀▀═╝ ╚═╝  ╚═╝    ╚══════╝ ╚═════╝ ╚═════╝  ╚═════╝    ╚═╝   
    """)
    print(Fore.YELLOW + "  Web Quality Analyzer + Test Case Generator")
    print(Fore.WHITE  + "  by Varun V | github.com/varun222004")
    print(Fore.CYAN   + "  " + "─" * 60)
    print()


def print_scan_report(scan_result):
    url         = scan_result['url']
    status_code = scan_result['status_code']
    load_time   = scan_result['load_time']
    broken_links= scan_result['broken_links']
    total_links = scan_result['total_links']
    total_images= scan_result['total_images']
    missing_alt = scan_result['missing_alt']
    meta        = scan_result['meta']

    print()
    print(Fore.CYAN   + "  " + "─" * 60)
    print(Fore.YELLOW + "  SCAN REPORT")
    print(Fore.WHITE  + f"  Target  : {url}")
    print(Fore.WHITE  + f"  Scanned : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(Fore.CYAN   + "  " + "─" * 60)

    # Status code
    sc = Fore.GREEN if status_code == 200 else Fore.RED
    sb = "[PASS]" if status_code == 200 else "[FAIL]"
    print(sc + f"  {sb}  Status Code       : {status_code}")

    # Load time
    lt = Fore.GREEN if load_time < 2 else Fore.YELLOW if load_time < 4 else Fore.RED
    lb = "[PASS]" if load_time < 2 else "[WARN]" if load_time < 4 else "[FAIL]"
    print(lt + f"  {lb}  Load Time         : {load_time}s")

    # Broken links
    lc = Fore.GREEN if len(broken_links) == 0 else Fore.RED
    lb2 = "[PASS]" if len(broken_links) == 0 else "[FAIL]"
    print(lc + f"  {lb2}  Broken Links      : {len(broken_links)} found (checked 20 of {total_links})")
    for bl in broken_links:
        print(Fore.RED + f"         → {bl['url']} [{bl['status']}]")

    # Images
    ic = Fore.GREEN if len(missing_alt) == 0 else Fore.YELLOW
    ib = "[PASS]" if len(missing_alt) == 0 else "[WARN]"
    print(ic + f"  {ib}  Images            : {total_images} total, {len(missing_alt)} missing alt tags")

    # Meta title
    mc = Fore.GREEN if meta['title'] else Fore.RED
    mb = "[PASS]" if meta['title'] else "[FAIL]"
    title_display = (meta['title'][:35] + '...') if meta['title'] and len(meta['title']) > 35 else meta['title']
    print(mc + f"  {mb}  Meta Title        : {title_display if meta['title'] else 'Missing'}")

    # Meta description
    dc = Fore.GREEN if meta['description'] else Fore.RED
    db = "[PASS]" if meta['description'] else "[FAIL]"
    print(dc + f"  {db}  Meta Description  : {'Present' if meta['description'] else 'Missing'}")

    print(Fore.CYAN + "  " + "─" * 60)


def print_test_cases(test_cases):
    print()
    print(Fore.CYAN   + "  " + "─" * 60)
    print(Fore.YELLOW + f"  GENERATED TEST CASES ({len(test_cases)} total)")
    print(Fore.CYAN   + "  " + "─" * 60)

    for tc in test_cases:
        p_color = Fore.RED if tc['Priority'] == 'High' else Fore.YELLOW if tc['Priority'] == 'Medium' else Fore.WHITE
        s_color = Fore.GREEN if tc['Status'] == 'PASS' else Fore.RED if tc['Status'] == 'FAIL' else Fore.CYAN
        print(p_color + f"  {tc['TC_ID']}  [{tc['Module']}]  {tc['Title']}")
        print(s_color + f"         Priority: {tc['Priority']}  |  Status: {tc['Status']}")

    print(Fore.CYAN + "  " + "─" * 60)


def save_json_report(scan_result):
    domain = scan_result['url'].replace('https://', '').replace('http://', '').split('/')[0].replace('.', '_')
    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = REPORTS_DIR / f"report_{domain}_{date_str}.json"

    report = {
        "url": scan_result['url'],
        "timestamp": datetime.now().isoformat(),
        "status_code": scan_result['status_code'],
        "load_time_seconds": scan_result['load_time'],
        "broken_links": scan_result['broken_links'],
        "images": {
            "total": scan_result['total_images'],
            "missing_alt_count": len(scan_result['missing_alt'])
        },
        "meta": scan_result['meta']
    }

    with open(filename, 'w') as f:
        json.dump(report, f, indent=2)

    return filename


def save_csv_test_cases(test_cases, url):
    domain = url.replace('https://', '').replace('http://', '').split('/')[0].replace('.', '_')
    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = REPORTS_DIR / f"testcases_{domain}_{date_str}.csv"

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'TC_ID', 'Module', 'Title', 'Steps', 'Expected Result', 'Priority', 'Status'
        ])
        writer.writeheader()
        writer.writerows(test_cases)

    return filename


def print_footer(report_file, tc_file):
    print()
    print(Fore.GREEN + f"  >> Report saved    : {report_file}")
    print(Fore.GREEN + f"  >> Test cases saved: {tc_file}")
    print()
    print(Fore.CYAN   + "  " + "─" * 60)
    print(Fore.YELLOW + "  QA Scout complete. Happy testing!")
    print(Fore.CYAN   + "  " + "─" * 60)
    print()