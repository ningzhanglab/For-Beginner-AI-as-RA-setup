// Small lesson components. Each one upgrades plain content that already reads
// correctly without this file. Nothing is sent or stored.
(function () {
  var all = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var el = function (tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  };
  var button = function (text, cls) { var b = el('button', cls || 'w-btn', text); b.type = 'button'; return b; };
  var target = function (mark) {
    var n = mark.parentElement.tagName === 'P' && mark.parentElement.textContent.trim() === '' ? mark.parentElement : mark;
    return n.nextElementSibling;
  };

  // 1. Claim and evidence: point at a claim, see the words behind it
  var claims = all('[data-claim]');
  claims.forEach(function (claim) {
    var key = claim.dataset.claim;
    var b = button(claim.textContent, 'w-claim');
    b.setAttribute('aria-pressed', 'false');
    claim.textContent = '';
    claim.append(b);
    var paint = function (on) {
      all('[data-e="' + key + '"]').forEach(function (e) { e.classList.toggle('w-hit', on); });
    };
    var pinned = function () { return b.getAttribute('aria-pressed') === 'true'; };
    b.addEventListener('mouseenter', function () { paint(true); });
    b.addEventListener('mouseleave', function () { paint(pinned()); });
    b.addEventListener('focus', function () { paint(true); });
    b.addEventListener('blur', function () { paint(pinned()); });
    b.addEventListener('click', function () {
      var on = !pinned();
      all('.w-claim').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
      all('[data-e]').forEach(function (e) { e.classList.remove('w-hit'); });
      b.setAttribute('aria-pressed', String(on));
      paint(on);
    });
  });

  // 2. Review changes: decide first, then compare
  all('[data-widget="review"]').forEach(function (mark) {
    var box = target(mark);
    if (!box) return;
    var rows = all('tbody tr', box);
    var reset = button('Start again');
    var resets = [];
    rows.forEach(function (row) {
      var cells = row.cells;
      var right = cells[1].textContent.trim();
      var reason = cells[2].textContent.trim();
      var line = cells[0].textContent.trim();
      var keep = button('Keep'), drop = button('Reject');
      var out = el('span', 'w-result');
      out.setAttribute('role', 'status');
      keep.setAttribute('aria-label', 'Keep: ' + line);
      drop.setAttribute('aria-label', 'Reject: ' + line);
      cells[1].textContent = '';
      cells[1].append(keep, drop);
      cells[2].textContent = '';
      cells[2].append(out);
      var choose = function (choice, pressed) {
        keep.setAttribute('aria-pressed', String(pressed === keep));
        drop.setAttribute('aria-pressed', String(pressed === drop));
        out.textContent = (choice === right ? 'Yes. ' : 'Look again. ') + right + ': ' + reason;
        out.classList.toggle('w-no', choice !== right);
      };
      keep.addEventListener('click', function () { choose('Keep', keep); });
      drop.addEventListener('click', function () { choose('Reject', drop); });
      resets.push(function () {
        keep.setAttribute('aria-pressed', 'false');
        drop.setAttribute('aria-pressed', 'false');
        out.textContent = '';
      });
    });
    reset.addEventListener('click', function () { resets.forEach(function (f) { f(); }); });
    box.after(reset);
  });

  // 3. Quick check: a list of options, followed by a collapsed answer
  all('[data-widget^="quiz-"]').forEach(function (mark, n) {
    var list = target(mark);
    var answer = list && list.nextElementSibling;
    if (!answer || answer.tagName !== 'DETAILS') return;
    var right = Number(mark.dataset.widget.split('-')[1]) - 1;
    var why = answer.textContent.replace(answer.querySelector('summary').textContent, '').trim();
    var set = el('fieldset', 'w-quiz');
    var legend = el('legend', 'w-sr', 'Choose one answer');
    var out = el('p', 'w-result');
    out.setAttribute('role', 'status');
    set.append(legend);
    all('li', list).forEach(function (li, i) {
      var label = el('label'), input = el('input');
      input.type = 'radio';
      input.name = 'quiz' + n;
      label.append(input, document.createTextNode(' ' + li.textContent.trim()));
      input.addEventListener('change', function () {
        out.textContent = (i === right ? 'Yes. ' : 'Not this one. ') + (i === right ? why : 'Check the source again, then try another.');
        out.classList.toggle('w-no', i !== right);
      });
      set.append(label);
    });
    set.append(out);
    list.replaceWith(set);
  });

  // 4. Brief builder: four answers become a task brief you can copy
  all('[data-widget="builder"]').forEach(function (mark) {
    var after = target(mark);
    if (!after) return;
    var form = el('div', 'w-builder');
    form.append(el('p', 'w-label', 'Build your own'));
    form.append(el('p', 'w-hint', 'Your words stay in this page. Nothing is sent or saved, so copy the result before you leave.'));
    var fields = [
      ['Question', 'What does this passage say about who completed the survey?'],
      ['Materials', 'Only the passage.'],
      ['Limits', 'Do not infer anything about employment.'],
      ['Output', 'One sentence with a quote, and one open question.']
    ];
    var inputs = fields.map(function (f) {
      var label = el('label', '', f[0]), input = el('textarea');
      input.rows = 2;
      input.placeholder = 'Example: ' + f[1];
      label.append(input);
      form.append(label);
      return input;
    });
    var out = el('pre'), copy = button('Copy brief'), status = el('span', 'w-result');
    out.setAttribute('aria-label', 'Your brief');
    status.setAttribute('role', 'status');
    var render = function () {
      out.textContent = fields.map(function (f, i) {
        return f[0] + ': ' + (inputs[i].value.trim() || '(not filled in)');
      }).join('\n');
      status.textContent = '';
    };
    form.addEventListener('input', render);
    copy.addEventListener('click', async function () {
      try {
        await navigator.clipboard.writeText(out.textContent);
        status.textContent = 'Copied';
      } catch (e) {
        status.textContent = 'Select the text above and copy it manually.';
      }
    });
    render();
    form.append(out, copy, status);
    after.after(form);
  });

  // Printing shows every collapsed card
  var opened = [];
  addEventListener('beforeprint', function () {
    opened = all('details.card:not([open])');
    opened.forEach(function (d) { d.open = true; });
  });
  addEventListener('afterprint', function () {
    opened.forEach(function (d) { d.open = false; });
    opened = [];
  });
})();

// The reading shell adds a second Previous/Next bar. It is wider than the text
// and lists pages alphabetically, so keep only the page's own bar, which follows
// the course order. The shell is generated elsewhere; don't edit it here.
addEventListener('load', function () {
  var shell = document.querySelector('econ-reader');
  if (!shell || !shell.shadowRoot || !document.querySelector('.original-pages .pager a, main .pager a')) return;
  var style = document.createElement('style');
  style.textContent = '.pager { display: none !important; }';
  shell.shadowRoot.append(style);
});
