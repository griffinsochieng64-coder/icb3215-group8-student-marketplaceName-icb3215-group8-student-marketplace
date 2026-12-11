/* common.js - helpers shared by every page */
const WISH_KEY = "wishlist", POST_KEY = "postedItems";
const CAT_STYLE = {Electronics:["💻","#4f46e5","#06b6d4"],Books:["📚","#f59e0b","#ef4444"],Furniture:["🛋️","#ec4899","#f97316"],
  Clothing:["👕","#1d4ed8","#38bdf8"],Home:["🏠","#dc2626","#fb923c"],Sports:["⚽","#16a34a","#22d3ee"],Other:["🎁","#7c3aed","#f472b6"]};

function read(key){ try { return JSON.parse(localStorage.getItem(key)) || []; } catch { return []; } }
function write(key, v){ localStorage.setItem(key, JSON.stringify(v)); updateBadge(); }
const getWish = () => read(WISH_KEY);

/* Load items from JSON file and join with items posted by the user */
async function loadItems(){
  const res = await fetch("data/items.json");
  if(!res.ok) throw new Error("load failed");
  const base = await res.json();
  return [...read(POST_KEY), ...base];
}
/* Colourful picture (SVG) so images always appear */
function itemImage(it){
  const s = CAT_STYLE[it.category] || CAT_STYLE.Other;
  const e = it.emoji || s[0], c1 = it.c1 || s[1], c2 = it.c2 || s[2];
  const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='400' height='250'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='${c1}'/><stop offset='1' stop-color='${c2}'/></linearGradient></defs><rect width='400' height='250' fill='url(#g)'/><circle cx='350' cy='40' r='80' fill='#fff' opacity='.15'/><circle cx='30' cy='230' r='70' fill='#fff' opacity='.12'/><text x='200' y='150' font-size='96' text-anchor='middle'>${e}</text></svg>`;
  return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
}
const money = n => "KES " + Number(n).toLocaleString();
function toggleWish(id){
  const w = getWish(), i = w.indexOf(id);
  i === -1 ? w.push(id) : w.splice(i, 1);
  write(WISH_KEY, w);
}
/* Build one item card (used by browse and wishlist pages) */
function makeCard(it, onChange){
  const card = document.createElement("article");
  card.className = "card";
  const liked = getWish().includes(it.id);
  card.innerHTML = `<img loading="lazy" src="${itemImage(it)}" alt="${it.title}">
    <button class="heart ${liked ? "on" : ""}" title="Save to wishlist">${liked ? "❤️" : "🤍"}</button>
    <div class="body"><span class="price">${money(it.price)}</span><strong>${it.title}</strong>
    <div><span class="tag">${it.category}</span> <span class="tag">${it.condition}</span>${it.mine ? ' <span class="tag mine">Your listing</span>' : ""}</div>
    <small>${it.desc}</small><small>👤 ${it.seller} · 📞 ${it.phone}</small>
    <a class="btn" href="tel:${it.phone}">Call seller</a>
    ${it.mine ? '<button class="btn del">Delete my listing</button>' : ""}</div>`;
  card.querySelector(".heart").addEventListener("click", () => { toggleWish(it.id); onChange(); });
  const del = card.querySelector(".del");
  if(del) del.addEventListener("click", () => {
    write(POST_KEY, read(POST_KEY).filter(p => p.id !== it.id));
    write(WISH_KEY, getWish().filter(w => w !== it.id)); onChange(true);
  });
  return card;
}
function updateBadge(){
  const b = document.getElementById("badge");
  if(b) b.textContent = getWish().length;
}
document.addEventListener("DOMContentLoaded", updateBadge);
