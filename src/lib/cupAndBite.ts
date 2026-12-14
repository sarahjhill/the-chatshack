// Shared data for the "Buy a Brew" feature (Donate page section, Home page
// widget): buying a drink or meal deal for someone at The ChatShack. This
// hands off to our standalone Cup & Bite donation app - a different
// checkout to the Stripe flow used elsewhere on the site, since that's
// where the real payment happens.
export const CUP_AND_BITE_URL = "https://chatshack-cup-and-bite.lovable.app/";

export const cupAndBiteItems = [
  { emoji: "\u{1F375}", name: "Tea", text: "A warm cuppa and a moment to sit.", price: "£2.00" },
  { emoji: "☕", name: "Coffee", text: "A proper coffee to start a chat.", price: "£2.50" },
  { emoji: "\u{1F964}", name: "Soft drink", text: "Something cold and fizzy.", price: "£1.50" },
  { emoji: "\u{1F4A7}", name: "Water", text: "A bottle of water, simple and kind.", price: "£1.00" },
  { emoji: "\u{1F96A}", name: "Meal deal", text: "Sandwich, snack and a drink.", price: "£4.50" },
];
