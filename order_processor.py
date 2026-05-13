'''
Ryan Gardanier
IS 303
Order Processor

inputs:
- get the name of the user
- ask for a dollar amount
- ask the status of the product (delivered, intransit, processing)

processes: 
- find the total revenue
- max order amount
- filter out orders over the dollar amount

outputs:
- total revenue amount
- find the largest order 
- display the count of orders by the status
'''

# make a dictionary of lists
print("Please enter the name of the customer, total amount, and the status of the order")
orders = []
while True:
    customer_name = input("Name of customer (or 'done' to stop): ")
    if customer_name.lower() == 'done':
        break
    amount = float(input((f"Order amount for {customer_name}: ")))
    status = input("Order status ('delivered', 'intransit', 'processing'): ").lower()
    order = {'customer':customer_name, 'amount':amount, 'status':status}
    orders.append(order)

# total revenue
total = 0
for order in orders:
    total += order['amount']

# max order amount
largest_order = None
for order in orders:
    if largest_order is None or order['amount'] > largest_order['amount']:
        largest_order = order

# filter orders above the dollar amount given by the user
threshold = float(input("Filter orders above: $"))
large_orders = []
for order in orders:
    if order['amount'] > threshold:
        large_orders.append(order)

# count the orders by the status of the order
delivered = 0
intransit = 0
processing = 0
for order in orders:
    if order['status'] == 'delivered':
        delivered += 1
    elif order['status'] == 'intransit':
        intransit += 1
    else:
        processing +=1
        

print(" --- here are the details of the batch of orders ---")
print(f"Total revenue: ${total}")
print(f"Largest order: ${largest_order['amount']}")
print(f"Orders above ${threshold}")
for order in large_orders:
    print(f" {order['customer']} - ${order['amount']}")
print(f"Amount of delivered orders: {delivered}")
print(f"Amount of in-transit orders: {intransit}")
print(f"Amount of processing orders: {processing}")
print(" --- end of report ---")

