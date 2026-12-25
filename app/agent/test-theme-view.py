# Dosya Yolu: REPO_ROOT/app/agent/test-theme-view.py
# Amac: Actual agent root response theme role and mode regression
# Modul - Test Python
# Version: 1.2.0
# Aciklama: Does not invoke the host/service or live API
# Bagimli Oldugu Katman: View | Test
from views.html_response_view import HtmlResponseView

def main():
    output = HtmlResponseView().render({"app_name": "JHoster Agent", "app_version": "3.79.0", "status": "ok"}).body.decode()
    assert '#F5F5F7' in output and '#202020' in output and '#E9FBF9' in output
    assert 'id="theme-mode"' in output and "localStorage.setItem('jhoster.theme',select.value)" in output
    assert 'background: var(--primary)' in output and 'color: var(--on-primary)' in output
    assert 'dry_run=true' in output and 'Install History' in output
    print("ACTUAL_AGENT_HTML_VIEW_PASS")

if __name__ == "__main__":
    main()
