(function () {
  var from = document.getElementById('hc-from');
  var to = document.getElementById('hc-to');
  var timeEl = document.getElementById('hc-time');
  var distEl = document.getElementById('hc-dist');
  var hoursEl = document.getElementById('hc-hours');

  function addGroup(select, label, items) {
    var og = document.createElement('optgroup');
    og.label = label;
    items.forEach(function (item) {
      var o = document.createElement('option');
      o.value = item.value;
      o.textContent = item.text;
      og.appendChild(o);
    });
    select.appendChild(og);
  }

  var originGroups = {};
  D.rows.forEach(function (r, i) {
    (originGroups[r.g] = originGroups[r.g] || []).push({ value: i, text: r.n });
  });
  Object.keys(originGroups).forEach(function (g) {
    addGroup(from, g === 'Area' ? 'Areas' : 'Our communities', originGroups[g]);
  });

  var destGroups = {}, destOrder = [];
  D.gates.forEach(function (g) {
    if (!destGroups[g.group]) { destGroups[g.group] = []; destOrder.push(g.group); }
    destGroups[g.group].push({ value: g.id, text: g.label });
  });
  destOrder.forEach(function (g) { addGroup(to, g, destGroups[g]); });

  function update() {
    var r = D.rows[from.value];
    var g = D.gates.filter(function (x) { return x.id === to.value; })[0];
    var v = r.t[g.id];
    if (v[1] < 1) {
      timeEl.textContent = 'Right there';
      distEl.textContent = r.n + ' and ' + g.label + ' are in the same area';
      hoursEl.textContent = '';
      return;
    }
    timeEl.textContent = 'About ' + v[0] + ' minutes';
    distEl.textContent = v[1] + ' miles from ' + r.n + ' to ' +
      g.label.replace(' (main gate, 24/7)', '') + ', with no traffic';
    hoursEl.textContent = g.hours ? 'Gate hours: ' + g.hours : '';
  }

  from.addEventListener('change', update);
  to.addEventListener('change', update);
  update();
})();
