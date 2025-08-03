
    const products = [
  { name: "Smartphone", category: "Electronics", price: 120, image: "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=400&q=80" },
  { name: "Jeans", category: "Clothing", price: 40, image: "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?auto=format&fit=crop&w=400&q=80" },
  { name: "Wrist Watch", category: "Accessories", price: 90, image: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=400&q=80" },
  { name: "Laptop", category: "Electronics", price: 600, image: "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=400&q=80" },
  { name: "T-Shirt", category: "Clothing", price: 25, image: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?auto=format&fit=crop&w=400&q=80" },
];

let currentCategory = 'All';
let currentPriceFilter = 'all';

function displayProducts() {
  const list = document.getElementById("product-list");
  list.innerHTML = "";

  const filtered = products.filter(p => {
    const categoryMatch = currentCategory === 'All' || p.category === currentCategory;

    let priceMatch = true;
    if (currentPriceFilter === '0-50') priceMatch = p.price <= 50;
    else if (currentPriceFilter === '50-100') priceMatch = p.price > 50 && p.price <= 100;
    else if (currentPriceFilter === '100+') priceMatch = p.price > 100;

    return categoryMatch && priceMatch;
  });

  filtered.forEach(product => {
    list.innerHTML += `
      <div class="product-card">
        <img src="${product.image}" alt="${product.name}" />
        <h3>${product.name}</h3>
        <p>$${product.price}</p>
      </div>
    `;
  });
}

function filterCategory(category) {
  currentCategory = category;
  displayProducts();
}

function filterPrice(range) {
  currentPriceFilter = range;
  displayProducts();
}

// Initial load
displayProducts();
