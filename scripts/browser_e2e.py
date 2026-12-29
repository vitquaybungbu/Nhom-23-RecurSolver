"""Browser acceptance against a running RecurSolver (real API, no mock routes).
Run backend on :8000 and built frontend via npm run preview; then run this script.
Requires Python playwright and Chromium (playwright install chromium).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', default='http://127.0.0.1:4173')
    parser.add_argument('--chromium', help='Optional path to an installed Chromium executable')
    parser.add_argument('--report', type=Path, default=Path('docs/validation/browser_e2e.json'))
    args = parser.parse_args()
    report = {'url': args.url, 'checks': [], 'status': 'unavailable'}
    try:
        from playwright.sync_api import expect, sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(executable_path=args.chromium, headless=True)
            try:
                page = browser.new_page(accept_downloads=True)
                page.set_default_timeout(15000)
                errors: list[str] = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                page.goto(args.url, wait_until='domcontentloaded')
                page.get_by_role('button', name='Giải truy hồi').click()
                expect(page.get_by_role('heading', name='Nghiệm tổng quát')).to_be_visible()
                expect(page.locator('.solution-result')).to_contain_text('Đạt')
                expect(page.locator('.mock-warning')).to_have_count(0)
                expect(page.locator('.solution-steps li').first).to_be_visible()
                report['checks'].append('solve_and_steps')
                with page.expect_download() as download:
                    page.get_by_role('button', name='Tải JSON').click()
                assert download.value.suggested_filename == 'loi_giai.json'
                payload = json.loads(Path(download.value.path()).read_text(encoding='utf-8'))
                assert payload['request']['recurrence']
                report['checks'].append('export_json')
                analyzer = page.locator('.tool-panel').first
                analyzer.locator('textarea').fill('1, 2, 4, 8, 16, 32')
                analyzer.get_by_role('spinbutton').fill('4')
                analyzer.get_by_role('button', name='Tìm truy hồi').click()
                expect(analyzer).to_contain_text('Khớp dữ liệu giữ lại')
                analyzer.get_by_role('button', name='Dùng bộ giải').click()
                expect(page.locator('#recurrence')).to_have_value('a(n)=(2)*a(n-1)')
                analyzer.get_by_role('button', name='Tính số hạng lớn').click()
                calculator = page.locator('#term-calculator')
                calculator.get_by_label('Chỉ số n (tối đa 10^18)').fill('20')
                calculator.get_by_role('button', name='Tính', exact=True).click()
                expect(calculator).to_contain_text('1048576')
                report['checks'].append('infer_transfer_compute')
                analyzer.locator('textarea').fill('1, 2, 4, 8, 17')
                analyzer.get_by_role('spinbutton').fill('4')
                analyzer.get_by_role('button', name='Tìm truy hồi').click()
                expect(analyzer).to_contain_text('Không khớp tại a(4)')
                expect(analyzer.get_by_role('button', name='Dùng bộ giải')).to_be_disabled()
                expect(analyzer.get_by_role('button', name='Tính số hạng lớn')).to_be_disabled()
                report['checks'].append('holdout_rejects_transfer')
                page.locator('#recurrence').fill('invalid')
                page.get_by_role('button', name='Giải truy hồi').click()
                expect(page.locator('#solver').get_by_role('alert')).to_be_visible()
                report['checks'].append('invalid_input')
                assert not errors, errors
                report['status'] = 'passed'
            finally:
                browser.close()
    except (ImportError, OSError) as exc:
        report['error'] = str(exc)
    except Exception as exc:
        report['status'] = ('unavailable' if 'ERR_BLOCKED_BY_ADMINISTRATOR' in str(exc)
                            or 'ERR_CONNECTION_REFUSED' in str(exc) else 'failed')
        report['error'] = str(exc)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(report['status'], args.report)
    return {'passed': 0, 'failed': 1, 'unavailable': 2}[report['status']]


if __name__ == '__main__':
    raise SystemExit(main())
