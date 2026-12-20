import React, { useState } from "react";

export function CheckoutPage() {
  const [amount, setAmount] = useState(100);

  async function submitCheckout() {
    const res = await fetch("/v1/checkout", {
      method: "POST",
      body: JSON.stringify({ amount }),
    });
    return res.json();
  }

  return <button onClick={submitCheckout}>Submit Order</button>;
}
