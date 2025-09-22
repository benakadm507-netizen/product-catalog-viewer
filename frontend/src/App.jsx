import { useState, useEffect } from "react";

function App() {
  const [product, setProduct] = useState(null);

  useEffect(() => {
    fetch("http://localhost:5000/api/products/123456")
      .then(res => res.json())
      .then(data => setProduct(data))
      .catch(err => console.error("Error fetching product:", err));
  }, []);

  if (!product) return <div>Loading...</div>;

  return (
    <div>
      <h1>{product.Name}</h1>
      <img src={product.ImageUrl} alt={product.Name} />
      <p>{product.Description}</p>
      {/* You can add your variant selectors and pricing table here */}
    </div>
  );
}

export default App;
