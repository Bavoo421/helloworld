(function(){
  // Animate numeric counters
  const counters = document.querySelectorAll('[data-counter]');
  const animate = (el, end) => {
    const duration = 1400; const start = 0; const startTs = performance.now();
    const step = (ts)=>{
      const p = Math.min((ts-startTs)/duration,1);
      const val = Math.floor(start + (end-start)*p);
      el.textContent = val + (el.textContent.trim().endsWith('+')?'+':'');
      if(p<1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((entries)=>{
    entries.forEach(e=>{ if(e.isIntersecting){ const n = parseInt(e.target.getAttribute('data-counter'),10)||0; animate(e.target,n); io.unobserve(e.target); } });
  },{threshold:.4});
  counters.forEach(c=>io.observe(c));
})();
