/* wishlist.js - wishlist.html: show only saved items */
const grid = document.getElementById("grid");
async function show(){
  const items = await loadItems(), w = getWish();
  const list = items.filter(i => w.includes(i.id));
  grid.innerHTML = list.length ? "" : '<p class="empty">💜 Your wishlist is empty. Tap the heart on any item to save it.</p>';
  list.forEach(i => grid.appendChild(makeCard(i, show)));
  document.getElementById("count").textContent = list.length;
}
show();
