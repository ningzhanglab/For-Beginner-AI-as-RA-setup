// AI as Your RA: small helpers. The site works without this file.
(function () {
  // Copy buttons on prompts and code
  document.querySelectorAll('.code .copy').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var code = btn.closest('.code').querySelector('pre').innerText;
      navigator.clipboard.writeText(code).then(function () {
        btn.textContent = 'Copied';
        btn.classList.add('done');
        setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove('done'); }, 1800);
      }, function () { btn.textContent = 'Select and copy'; });
    });
  });
  // Open the page list on wide screens
  var menu = document.querySelector('.menu');
  if (menu && window.matchMedia('(min-width: 961px)').matches) menu.open = true;
  // Remember ticked checklist items on this device only
  var key = 'airra:' + location.pathname;
  var boxes = document.querySelectorAll('li.task input');
  var saved = [];
  try { saved = JSON.parse(localStorage.getItem(key) || '[]'); } catch (e) {}
  boxes.forEach(function (box, i) {
    box.checked = saved.indexOf(i) !== -1;
    box.addEventListener('change', function () {
      var on = [];
      boxes.forEach(function (b, j) { if (b.checked) on.push(j); });
      try { localStorage.setItem(key, JSON.stringify(on)); } catch (e) {}
    });
  });
})();
