// AI as Your RA: small helpers. The site works without this file.
(function () {
  // Copy buttons on prompts and code
  document.querySelectorAll('.code .copy').forEach(function (btn) {
    btn.hidden = false;
    var status = document.createElement('span');
    status.setAttribute('role', 'status');
    btn.before(status);
    btn.addEventListener('click', async function () {
      var code = btn.closest('.code').querySelector('code');
      try {
        await navigator.clipboard.writeText(code.textContent.trimEnd());
        status.textContent = 'Copied';
      } catch (error) {
        status.textContent = 'Select the text below and copy it manually.';
      }
    });
  });

  // Open the page list on wide screens
  var menu = document.querySelector('.menu');
  if (menu) {
    var wide = window.matchMedia('(min-width: 1024px)');
    menu.open = wide.matches;
    wide.addEventListener('change', function () { menu.open = wide.matches; });
  }
  // Remember ticked checklist items on this device only
  var key = 'airra:' + location.pathname;
  var boxes = document.querySelectorAll('li.task input');
  var saved = [];
  try { saved = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) {}
  if (!Array.isArray(saved)) saved = [];
  boxes.forEach(function (box, i) {
    box.checked = saved.indexOf(i) !== -1;
    box.addEventListener('change', function () {
      var on = [];
      boxes.forEach(function (b, j) { if (b.checked) on.push(j); });
      try { localStorage.setItem(key, JSON.stringify(on)); } catch (e) {}
    });
  });
})();
