from pyscript import document

def create_order(event=None):
    output = document.getElementById("output")
    output.innerHTML = ""

    name = document.getElementById("cust_name").value.strip()
    address = document.getElementById("cust_address").value.strip()
    contact = document.getElementById("cust_contact").value.strip()

    menu = {
        "stroganoff": ("Beef Stroganoff", 85.00),
        "cheeseroll": ("Cheese Rolls", 45.00),
        "gardensalad": ("Garden Salad", 120.00),
        "lemonade": ("Lemonade", 35.00),
        "mineral": ("Mineral Water", 25.00)
    }

    total = 0
    ordered_items = []

    for item_id, (label, price) in menu.items():
        checkbox = document.getElementById(item_id)
        if checkbox.checked:
            ordered_items.append(label)
            total += price

    if not name or not address or not contact:
        output.innerHTML = "<p style='color:#ff6666;'> Please fill in all customer details.</p>"
        return

    if not ordered_items:
        output.innerHTML = "<p style='color:#ff6666;'> Please select at least one item.</p>"
        return

    message = f"""
    <div class='receipt'>
        <h3>🧾 Order Summary</h3>
        <p><strong>Name:</strong> {name}</p>
        <p><strong>Address:</strong> {address}</p>
        <p><strong>Contact:</strong> {contact}</p>
        <p><strong>Items:</strong> {', '.join(ordered_items)}</p>
        <p><strong>Total:</strong> ₱{total:.2f}</p>
    </div>
    """

    output.innerHTML = message
