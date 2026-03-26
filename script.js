let cart = [];
let total = 0;

// ---------------- LOAD PRODUCTS ----------------
fetch("http://127.0.0.1:5000/products")
.then(res => res.json())
.then(data => {
  let div = document.getElementById("products");

  data.forEach(p => {
    let btn = document.createElement("button");
    btn.innerText = p.name + " ₹" + p.price;

    btn.onclick = () => addToCart(p);

    div.appendChild(btn);
    div.appendChild(document.createElement("br"));
  });
});

// ---------------- ADD TO CART ----------------
function addToCart(product) {
  let item = cart.find(i => i.name === product.name);

  if (item) {
    item.qty += 1;
  } else {
    cart.push({ name: product.name, price: product.price, qty: 1 });
  }

  updateCart();
}

// ---------------- UPDATE CART ----------------
function updateCart() {
  let div = document.getElementById("cart");
  div.innerHTML = "";

  total = 0;

  cart.forEach(item => {
    let p = document.createElement("p");

    let itemTotal = item.price * item.qty;
    total += itemTotal;

    p.innerText = `${item.name} - ₹${item.price} x ${item.qty} = ₹${itemTotal}`;
    div.appendChild(p);
  });

  document.getElementById("total").innerText = "Total: ₹" + total;
}

// ---------------- PLACE ORDER ----------------
function placeOrder() {
  if (cart.length === 0) {
    alert("Cart is empty ❌");
    return;
  }

  fetch("http://127.0.0.1:5000/order", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      items: cart,
      total: total
    })
  })
  .then(res => res.json())
  .then(data => {
    alert("Order Placed ✅");

    cart = [];
    total = 0;
    updateCart();
  });
}

// ---------------- LOAD ORDERS ----------------
function loadOrders() {
  fetch("http://127.0.0.1:5000/orders")
    .then(res => res.json())
    .then(data => {
      let div = document.getElementById("orders");
      div.innerHTML = "";

      data.forEach((o, index) => {
        let box = document.createElement("div");
        box.style.border = "1px solid black";
        box.style.margin = "10px";
        box.style.padding = "10px";

        let title = document.createElement("h4");
        title.innerText = "Order #" + (index + 1);

        let items = document.createElement("p");
        items.innerText = "Items: " + JSON.stringify(o.items);

        let total = document.createElement("p");
        total.innerText = "Total: ₹" + o.total;

        box.appendChild(title);
        box.appendChild(items);
        box.appendChild(total);

        div.appendChild(box);
      });
    });
}