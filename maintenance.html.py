<!-- ===== maintenance.html ===== -->
<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>FNdropmapAi — メンテナンス中</title>
  <style>
    :root{--bg:#0f1724;--card:#0b1220;--accent:#60a5fa;--muted:#9aa7bd}
    html,body{height:100%;margin:0;font-family:Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial}
    body{background:linear-gradient(180deg,#071126 0%,#08111a 100%);color:#e6eef8;display:flex;align-items:center;justify-content:center;padding:24px}
    .card{max-width:980px;width:100%;background:rgba(255,255,255,0.02);border-radius:12px;padding:28px;box-shadow:0 10px 30px rgba(2,6,23,0.6);display:grid;grid-template-columns:1fr 320px;gap:24px}
    h1{margin:0 0 10px 0;font-size:26px}
    p.lead{margin:0 0 18px 0;color:var(--muted)}
    .logo{display:flex;align-items:center;gap:10px}
    .logo .dot{width:44px;height:44px;border-radius:10px;background:linear-gradient(135deg,var(--accent),#7dd3fc);display:flex;align-items:center;justify-content:center;font-weight:700;color:#05203a}
    .meta{font-size:13px;color:var(--muted);margin-top:8px}
    .actions{margin-top:16px}
    .btn{display:inline-block;padding:10px 14px;border-radius:8px;text-decoration:none;font-weight:600}
    .btn-primary{background:linear-gradient(90deg,var(--accent),#38bdf8);color:#042034}
    .btn-ghost{border:1px solid rgba(255,255,255,0.06);color:var(--muted);background:transparent}
    .right{background:linear-gradient(180deg,rgba(255,255,255,0.02),transparent);padding:18px;border-radius:10px}
    .status{display:flex;flex-direction:column;gap:10px}
    .status .row{display:flex;justify-content:space-between;align-items:center}
    .pill{padding:6px 10px;border-radius:999px;font-weight:700;font-size:13px}
    .up{background:rgba(34,197,94,0.12);color:#86efac}
    .down{background:rgba(239,68,68,0.12);color:#fecaca}
    footer{grid-column:1/-1;margin-top:14px;color:var(--muted);font-size:13px}
    @media(max-width:880px){.card{grid-template-columns:1fr;gap:14px}}
  </style>
</head>
<body>
  <main class="card" role="main">
    <section>
      <div class="logo">
        <div class="dot">FD</div>
        <div>
          <h1>FNdropmapAi はただいまメンテナンス中です</h1>
          <p class="lead">現在、サーバー停止のためサービスを一時的にご利用いただけません。ご不便をおかけして申し訳ありません。</p>
          <div class="meta">復旧見込み: <strong id="eta">2025/10/22</strong></div>
          <div class="actions">
            <a class="btn btn-primary" id="statusBtn" href="status.html">ステータスページを見る</a>
            <a class="btn btn-ghost" href="/">トップに戻る</a>
          </div>
        </div>
      </div>
      <div style="margin-top:18px;color:var(--muted);line-height:1.6">
        <p>運営チームは原因調査と復旧作業を進めています。重要な更新はステータスページで随時公開します。お急ぎの場合は <a href="mailto:viggyanfv@gmail.com">vigyanfv@gmail.com</a> にご連絡ください。</p>
      </div>
    </section>

    <aside class="right">
      <h3 style="margin:0 0 8px 0">主要コンポーネント</h3>
      <div class="status">
        <div class="row"><div>API サーバー</div><div class="pill down">停止</div></div>
        <div class="row"><div>DB (Postgres)</div><div class="pill down">停止</div></div>
        <div class="row"><div>ジョブキュー</div><div class="pill up">稼働</div></div>
        <div class="row"><div>ステータスページ</div><div class="pill up">稼働</div></div>
      </div>
      <div style="margin-top:12px;color:var(--muted);font-size:13px">最終更新: <span id="updated">--</span></div>
    </aside>

    <footer>
      HTTP ステータスコード: <strong>503 Service Unavailable</strong><br>
      ヘッダー: <code>Retry-After: 3600</code> 
    </footer>
  </main>

  <script>
    // サンプルスクリプト: ステータスページから情報を取得できる場合にボタンを更新
    (function(){
      var statusBtn = document.getElementById('statusBtn');
      var updated = document.getElementById('updated');
      var eta = document.getElementById('eta');

      // ここをステータスAPIのURLに差し替えると自動反映されます
      var statusApi = '/status.json';

      fetch(statusApi).then(function(r){
        if(!r.ok) throw 0; return r.json();
      }).then(function(j){
        if(j && j.eta) eta.textContent = j.eta;
        if(j && j.updated) updated.textContent = j.updated;
        if(j && j.url) statusBtn.href = j.url;
      }).catch(function(){
        var now = new Date();
        updated.textContent = now.toLocaleString();
      });
    })();
  </script>
</body>
</html>
