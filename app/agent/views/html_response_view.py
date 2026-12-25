# 📄 Dosya Yolu: E:\JHoster\app\agent\views\html_response_view.py
# 📌 Amac: JHoster agent HTML response ciktilarini standart hale getirir
# 📌 Modul - FileType
# Version: 1.2.0
# Aciklama: Root endpoint icin HTML view katmani
# Bagimli Oldugu Katman: View

from typing import Any

from fastapi.responses import HTMLResponse


class HtmlResponseView:
    def render(self, response_data: dict[str, Any]) -> HTMLResponse:
        html_content = self._build_html(response_data)
        return HTMLResponse(content=html_content, status_code=200)

    def _build_html(self, response_data: dict[str, Any]) -> str:
        app_name = response_data.get("app_name", "JHoster Agent")
        app_version = response_data.get("app_version", "0.0.0")
        status = response_data.get("status", "unknown")
        health_url = response_data.get("health_url", "#")
        components_url = response_data.get("components_url", "#")
        docs_url = response_data.get("docs_url", "#")
        history_url = "/api/v1/install/history"

        return f"""
<!doctype html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{app_name}</title>
  <style>
    :root {{
      --background: #F5F5F7;
      --surface: #FFFFFF;
      --surface-muted: #ECECEF;
      --text: #1D1D1F;
      --text-muted: #5B5B60;
      --primary: #005DB8;
      --on-primary: #FFFFFF;
      --accent: #0A84FF;
      --border: #787880;
      --focus: #0055A5;
      --success: #166534;
      --warning: #92400E;
      --error: #B91C1C;
      --info: #1D4ED8;
    }}
    :root[data-theme="dark"] {{
      --background: #202020;
      --surface: #2B2B2B;
      --surface-muted: #383838;
      --text: #F5F5F5;
      --text-muted: #C8C8C8;
      --primary: #8EC5FF;
      --on-primary: #101B2A;
      --accent: #60CDFF;
      --border: #8C8C8C;
      --focus: #9BCBFF;
      --success: #86EFAC;
      --warning: #FDE68A;
      --error: #FCA5A5;
      --info: #93C5FD;
    }}
    :root[data-theme="turkuaz"] {{
      --background: #E9FBF9;
      --surface: #FFFFFF;
      --surface-muted: #CCFBF1;
      --text: #115E59;
      --text-muted: #475569;
      --primary: #0F766E;
      --on-primary: #FFFFFF;
      --accent: #0D9488;
      --border: #0F766E;
      --focus: #115E59;
      --success: #166534;
      --warning: #92400E;
      --error: #B91C1C;
      --info: #1D4ED8;
    }}
    @media (prefers-color-scheme: dark) {{
      :root:not([data-theme]) {{
        --background: #202020;
        --surface: #2B2B2B;
        --surface-muted: #383838;
        --text: #F5F5F5;
        --text-muted: #C8C8C8;
        --primary: #8EC5FF;
        --on-primary: #101B2A;
        --accent: #60CDFF;
        --border: #8C8C8C;
        --focus: #9BCBFF;
        --success: #86EFAC;
        --warning: #FDE68A;
        --error: #FCA5A5;
        --info: #93C5FD;
      }}
    }}
    body {{
      margin: 0;
      font-family: Arial, sans-serif;
      background: var(--background);
      color: var(--text);
    }}
    .page {{
      max-width: 900px;
      margin: 64px auto;
      padding: 0 20px;
    }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 18px;
      padding: 32px;
      box-shadow: 0 16px 40px rgba(24, 32, 51, 0.08);
    }}
    .status {{
      display: inline-block;
      padding: 7px 12px;
      border-radius: 999px;
      background: #e8f7ef;
      color: #167344;
      font-weight: 700;
      font-size: 13px;
    }}
    h1 {{
      margin: 18px 0 8px;
      font-size: 34px;
    }}
    p {{
      line-height: 1.6;
      color: var(--text-muted);
    }}
    .links {{
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 22px;
    }}
    a {{
      display: inline-block;
      padding: 12px 16px;
      border-radius: 12px;
      text-decoration: none;
      background: var(--primary);
      color: var(--on-primary);
      font-weight: 700;
    }}
    a.secondary {{
      background: var(--surface-muted);
      color: var(--text);
    }}
    a:focus-visible, select:focus-visible {{ outline: 2px solid var(--focus); outline-offset: 2px; }}
    select {{ background: var(--surface); color: var(--text); border: 1px solid var(--border); }}
    code {{
      background: var(--surface-muted);
      padding: 3px 6px;
      border-radius: 6px;
    }}
  </style>
</head>
<body>
  <main class="page">
    <section class="card">
      <span class="status">{status}</span>
      <h1>{app_name}</h1>
      <label>Gorunum <select id="theme-mode"><option value="system">Sistem</option><option value="light">Acik</option><option value="dark">Koyu</option><option value="turkuaz">Turkuaz</option></select></label>
      <p>Agent calisiyor. Bu surum component manifestlerini YAML dosyalarindan okuyup guvenli executor ile planlayabilir.</p>
      <p>Version: <strong>{app_version}</strong></p>
      <p>Executor varsayilan olarak <code>dry_run=true</code> modunda calisir.</p>
      <div class="links">
        <a href="{components_url}">Components</a>
        <a class="secondary" href="{history_url}">Install History</a>
        <a class="secondary" href="{health_url}">Health Check</a>
        <a class="secondary" href="{docs_url}">API Docs</a>
      </div>
    </section>
  </main>
  <script>
    (() => {{
      const select = document.getElementById('theme-mode');
      const valid = ['system','light','dark','turkuaz'];
      function apply(mode) {{
        if (!valid.includes(mode)) mode = 'system';
        select.value = mode;
        if (mode === 'system') delete document.documentElement.dataset.theme;
        else document.documentElement.dataset.theme = mode;
      }}
      let saved = 'system';
      try {{ saved = localStorage.getItem('jhoster.theme') || saved; }} catch (_) {{}}
      apply(saved);
      select.addEventListener('change', () => {{
        apply(select.value);
        try {{ localStorage.setItem('jhoster.theme',select.value); }} catch (_) {{}}
      }});
    }})();
  </script>
</body>
</html>
"""
