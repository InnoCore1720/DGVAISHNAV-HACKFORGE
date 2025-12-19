export default function Payments() {
  const pay = () => {
    window.location.href =
      "upi://pay?pa=demo@rupay&pn=SocialTab&am=100&cu=INR";
  };

  return (
    <div>
      <h3>Settle Gently</h3>
      <p>Only if you’re comfortable.</p>
      <button onClick={pay}>Pay via RuPay</button>
    </div>
  );
}
