from datetime import datetime, timedelta

categories = set()
dispatch_system = []
customer_count = []
dispatch_addresses = []
order_history = []

shipment_status = ("Order Placed", "Packed", "Dispatched", "Delivered", "Cancelled")

shipping_rates = (
    ("Standard", 50), 
    ("Express", 100)  
)

inventory = {
    "Electronics" : [ { "Item Name" : "Laptop",
                        "Item Code" : 1234,
                        "Price" : 50000,
                        "Quantity" : 200,
                        "Weight_kg" : 3 },

                        {"Item Name" : "Mobile",
                        "Item Code" : 4567,
                        "Price" : 9000 ,
                        "Quantity" : 500,
                        "Weight_kg" : 1 },

                        {"Item Name" : "Ceiling Fans" ,
                        "Item Code" : 8765 ,
                        "Price" : 10000 ,
                        "Quantity" : 100,
                        "Weight_kg" : 3 }
 ],
    "Eatables" :[ { "Item Name" : "Lays" ,
                        "Item Code" : 134 ,
                        "Price" : 50 ,
                        "Quantity" : 150,
                        "Weight_kg" : 0.3} ,

                        {"Item Name" : "Mariegold" ,
                        "Item Code" : 467 ,
                        "Price" : 200 ,
                        "Quantity" :700,
                        "Weight_kg" : 1} ,

                        {"Item Name" : "Chocolates" ,
                        "Item Code" : 875 ,
                        "Price" : 1000 ,
                        "Quantity" : 600,
                        "Weight_kg" : 3 }
 ] ,
    "Books" : [{"Item Name" : "Lab Manuals" ,
                        "Item Code" : 124 ,
                        "Price" : 5000 ,
                        "Quantity" : 200,
                        "Weight_kg" : 1 },

                        {"Item Name" : "Mangas" ,
                        "Item Code" : 448 ,
                        "Price" : 7000 ,
                        "Quantity" : 850,
                        "Weight_kg" : 5 },

                        {"Item Name" : "Story Books" ,
                        "Item Code" : 895 ,
                        "Price" : 1000 ,
                        "Quantity" : 950,
                        "Weight_kg" : 2 }
    ] 
}

def add_new_products():
    categ = input("Enter the category: ")
    item_name = input("Enter the name of the item: ")
    item_code = int(input("Enter the code of the item: "))
    item_price = int(input("Enter the price: "))
    item_quantity = int(input("Enter the quantity: "))
    item_weight = float(input("Enter the weight: "))

    product_details = {
        "Item Name": item_name,
        "Item Code": item_code,
        "Price": item_price,
        "Quantity": item_quantity,
        "Weight_kg": item_weight
    }

    if categ in inventory:
        inventory[categ].append(product_details)            
    else:
        inventory[categ] = [product_details]
        categories.add(categ)
    print(f"Product {item_name} added successfully to {categ}.")

categories = set(inventory.keys())

while True:
    print("\n" + "="*30)
    print("   MAIN PORTAL SELECTION")
    print("="*30)
    print("1. Admin Portal")
    print("2. Customer Portal")
    print("3. Exit System")
    portal = input("Enter choice: ")

    if portal == "3":
        print("Exiting...")
        break

    match portal:
        case "1":
            while True:
                print("\n--- ADMIN MENU ---")
                print("1. Add New Products")
                print("2. Check Order History")
                print("3. Back to Portal Selection")
                admin_choice = input("Enter choice: ")
                
                if admin_choice == "3":
                    break
                
                match admin_choice:
                    case "1":
                        add_new_products()
                    case "2":
                        print("\n--- COMPLETE ORDER HISTORY ---")
                        if not order_history:
                            print("No records found.")
                        else:
                            print(f"{'ID':<5} | {'Item':<15} | {'Qty':<5} | {'Time':<20}")
                            for record in order_history:
                                print(f"{record[0]:<5} | {record[1]:<15} | {record[2]:<5} | {record[3].strftime('%Y-%m-%d %H:%M')}")

        case "2":
            while True:
                print("\n---------------------")
                print("    CUSTOMER MENU")
                print("---------------------")
                print("1. Register for placing an order")
                print("2. Place an order")
                print("3. Cancel the order")
                print("4. Track your shipment")
                print("5. Back to Portal Selection")
                
                choice = input("Enter your choice: ")
                
                if choice == "5":
                    break
                
                match choice:
                    case "1":
                        while True:
                            Name = input("Enter your name: ")
                            if Name.isalpha():
                                print(f"Name: {Name}")
                                break
                            else:
                                print("Invalid Name.")
                        print("-"*80)
                        while True:
                            Contact_No = input("Enter your phone number: ")
                            if len(Contact_No) == 10 and Contact_No.isnumeric():
                                print(f"Phone Number: {Contact_No}")
                                break
                            else:
                                print("Invalid Number. Try again")
                        print("-"*80)    

                    case "2":
                        print("\n" + "-"*70 + "\n")
                        print("-----------------PLACE AN ORDER-------------")
                        Address = input("Enter your address: ")
                        print("Customer address recorded.....")
                        dispatch_address = input("Enter the address where you want to dispatch the items: ")
                        
                        print(f"Select Shipping Method: \n1. {shipping_rates[0][0]} (Rs.{shipping_rates[0][1]}/kg) \n2. {shipping_rates[1][0]} (Rs.{shipping_rates[1][1]}/kg)")
                        ship_choice = input("Enter choice (1 or 2): ")
                        
                        rate_name, rate_per_kg = shipping_rates[0] if ship_choice == "1" else shipping_rates[1]

                        customer_count.append([Name, Contact_No, Address])
                        order_id = len(customer_count)
                        print(f"Your order id is {order_id}")

                        while True:
                            order = input("Enter the items needed (or 'done' to finish): ")
                            if order == "done":
                                print("Successfully added items to the cart...")
                                break
                                
                            units = int(input("Enter the quantity: "))
                            print("Searching and calculating costs.....")
                            
                            found = False
                            for category, product_list in inventory.items():
                                for products in product_list:
                                    if products["Item Name"] == order:   
                                        found = True
                                        print(f"ITEM: {order} FOUND")
                                        
                                        if products["Quantity"] >= units:
                                            item_price = products["Price"]
                                            item_weight = products["Weight_kg"]
                                            
                                            total_item_cost = item_price * units
                                            total_shipping = (item_weight * units) * rate_per_kg
                                            grand_total = total_item_cost + total_shipping
                                            
                                            print(f"{units} units are available.")
                                            print(f"Total Weight: {item_weight * units}kg")
                                            print("-" * 30)
                                            print(f"Product Cost:  {total_item_cost}")
                                            print(f"Shipping ({rate_name}): {total_shipping}")
                                            print(f"TOTAL PAYABLE: {grand_total}")
                                            print("-" * 30)
                            
                                            products["Quantity"] -= units
                                            dispatch_system.append([order, units])
                                            order_history.append([order_id, order, units, datetime.now(), 0])
                                        else:
                                            print(f"{units} not available. Only {products['Quantity']} left.")
                                        break
                                if found: break
                            if not found:
                                print(f"{order} not found")

                        for items_dispatched in dispatch_system:
                            print(f"{items_dispatched[1]} units of {items_dispatched[0]} successfully packed...")

                        print("\n" + "-"*70 + "\n")
                        dispatch_addresses.append([Name, dispatch_address, order])
                        print(f"{order} to be dispatched to {dispatch_address}")

                    case "3":
                        cancel_id = input("Enter the Order ID you wish to cancel: ")
                        found_cancel = False
                        for record in order_history:
                            if str(record[0]) == cancel_id:  
                                found_cancel = True
                                if datetime.now() - record[3] <= timedelta(days=1):
                                    for category, items in inventory.items():
                                        for p in items:
                                            if p["Item Name"] == record[1]: 
                                                p["Quantity"] += record[2] 
                                                print(f"Cancellation Successful. {record[2]} units returned to stock.")
                                                order_history.remove(record)
                                                break
                                        else: continue
                                        break
                                else:
                                    print("Cancellation failed: Time limit (24hrs) exceeded.")
                                break
                        if not found_cancel:
                            print("ID does not exist.")
                        
                    case "4":
                        track_id = input("Enter your Order ID to track: ")
                        if track_id.isnumeric() and 0 < int(track_id) <= len(customer_count):
                            found_track = False
                            for record in order_history:
                                if str(record[0]) == track_id:
                                    found_track = True
                                    idx = int(track_id) - 1
                                    status_index = record[4]  
                                    
                                    print(f"--- Tracking Information for Order #{track_id} ---")
                                    print(f"Customer Name: {customer_count[idx][0]}")
                                    print(f"Current Status: {shipment_status[status_index]}")
                                    print(f"Destination: {dispatch_addresses[idx][1]}")
                                    break
                            if not found_track:
                                print("Order record found but processing has not started or it was cancelled.")
                        else:
                            print("ID does not exist.")
                        print("Tracking process complete.")