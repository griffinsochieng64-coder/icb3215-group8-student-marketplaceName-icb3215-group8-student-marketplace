/* sell.js - sell.html: validate the form, then save new listing in localStorage */
const form = document.getElementById("sellForm");
const rules = {
  title:    v => v.trim().length >= 3 || "Item name must be at least 3 characters.",
  category: v => v !== "" || "Choose a category.",
  price:    v => (Number(v) > 0 && Number(v) <= 1000000) || "Enter a price between 1 and 1,000,000.",
  condition:v => v !== "" || "Choose the condition.",
  seller:   v => /^[A-Za-z' .]{2,}$/.test(v.trim()) || "Enter your name (letters only).",
  phone:    v => /^(07|01)\d{8}$/.test(v.trim()) || "Phone must be like 0712345678.",
  desc:     v => v.trim().length >= 10 || "Describe the item in at least 10 characters."
};
form.addEventListener("submit", e => {
  e.preventDefault();
  let ok = true;
  for(const f in rules){
    const input = form.elements[f], r = rules[f](input.value);
    document.getElementById("err-" + f).textContent = r === true ? "" : r;
    input.classList.toggle("bad", r !== true);
    if(r !== true) ok = false;
  }
  if(!ok) return;
  const posted = read(POST_KEY);
  posted.unshift({ id: "u" + Date.now(), mine: true, title: form.title.value.trim(), category: form.category.value,
    price: Number(form.price.value), condition: form.condition.value, seller: form.seller.value.trim(),
    phone: form.phone.value.trim(), desc: form.desc.value.trim() });
  write(POST_KEY, posted);
  document.getElementById("msg").innerHTML = '<div class="success">✅ Your item is now for sale! <a href="index.html">View it on the marketplace</a></div>';
  form.reset();
});
