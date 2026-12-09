// Toggle sidebar di layar mobile
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.getElementById('sidebar-toggle');
  var sidebar = document.getElementById('sidebar');
  var overlay = document.getElementById('sidebar-overlay');

  function openSidebar() {
    sidebar.classList.remove('-translate-x-full');
    overlay.classList.remove('hidden');
  }
  function closeSidebar() {
    sidebar.classList.add('-translate-x-full');
    overlay.classList.add('hidden');
  }

  if (toggle) toggle.addEventListener('click', openSidebar);
  if (overlay) overlay.addEventListener('click', closeSidebar);

  // Toast notifications dari flash messages Flask
  var container = document.getElementById('toast-container');
  var messages = window.__flashMessages || [];
  var colorMap = {
    success: 'bg-emerald-600',
    danger: 'bg-red-600',
    warning: 'bg-amber-500',
    info: 'bg-slate-700',
  };

  messages.forEach(function (item, idx) {
    var category = item[0] || 'info';
    var text = item[1];
    var el = document.createElement('div');
    el.className = 'toast-item text-white text-sm font-medium rounded-lg shadow-lg px-4 py-3 ' + (colorMap[category] || colorMap.info);
    el.innerText = text;
    container.appendChild(el);

    setTimeout(function () {
      el.style.transition = 'opacity .3s ease';
      el.style.opacity = '0';
      setTimeout(function () { el.remove(); }, 300);
    }, 4000 + idx * 300);
  });
});
