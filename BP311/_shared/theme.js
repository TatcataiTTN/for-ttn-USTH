/* Colour themes + font size. The saved choice is applied in <head> before paint; this file builds the
   swatches inside every "Appearance" menu, so all pages offer the same themes. Colours: usth_theme.css. */
(function(){
  var root = document.documentElement;
  var GROUPS = [
    ["Light themes", [["light","Light","#fbfaf7","#c4101c"],["sepia","Sepia","#f4ecd8","#962816"],["ocean","Ocean","#eef7fb","#0a5c8f"],
                      ["forest","Forest","#f1f7ee","#2c6a2a"],["rose","Rose","#fdf2f5","#a8134a"],["slate","Slate","#e9edf2","#2f4a78"]]],
    ["Dark themes",  [["dark","Dark","#12151c","#9db2ff"],["midnight","Midnight","#050a18","#6fd3ff"],["plum","Plum","#1d1024","#ff8fc4"],
                      ["contrast","High contrast","#000000","#ffe100"]]]
  ];
  function current(){ return root.getAttribute('data-theme') || 'light'; }
  function mark(){ [].forEach.call(document.querySelectorAll('[data-set-theme]'), function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-set-theme') === current()); }); }
  function apply(t){
    if(t && t !== 'light') root.setAttribute('data-theme', t); else root.removeAttribute('data-theme');
    try{ localStorage.setItem('bp311:theme', t); }catch(e){}
    mark();
  }
  [].forEach.call(document.querySelectorAll('details.menu .pop'), function(pop){
    [].forEach.call(pop.querySelectorAll('[data-set-theme]'), function(b){ b.remove(); });
    var first = pop.firstChild;
    GROUPS.forEach(function(g){
      var head = document.createElement('div'); head.className = 'swgroup'; head.textContent = g[0];
      var grid = document.createElement('div'); grid.className = 'swatches';
      g[1].forEach(function(t){
        var b = document.createElement('button'); b.type = 'button'; b.setAttribute('data-set-theme', t[0]);
        var chip = document.createElement('span'); chip.className = 'chip'; chip.setAttribute('aria-hidden', 'true');
        chip.style.background = 'linear-gradient(135deg,' + t[2] + ' 50%,' + t[3] + ' 50%)';
        b.appendChild(chip); b.appendChild(document.createTextNode(t[1]));
        b.addEventListener('click', function(){ apply(t[0]); });
        grid.appendChild(b);
      });
      pop.insertBefore(head, first); pop.insertBefore(grid, first);
    });
  });
  mark();
  [].forEach.call(document.querySelectorAll('[data-set-font]'), function(b){
    b.addEventListener('click', function(){ var v = b.getAttribute('data-set-font'); root.style.fontSize = v; try{ localStorage.setItem('bp311:font', v); }catch(e){} });
  });
  try{ var f = localStorage.getItem('bp311:font'); if(f) root.style.fontSize = f; }catch(e){}
})();
