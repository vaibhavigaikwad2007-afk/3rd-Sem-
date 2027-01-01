
import java.util.*;

class FoodItem {
    private int id;
    private String name;
    private double price;

    public FoodItem(int id, String name, double price) {
        this.id = id;
        this.name = name;
        this.price = price;
    }

    public int getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public double getPrice() {
        return price;
    }

    public void display() {
        System.out.printf("%-5d %-25s Rs. %.2f%n",
                id, name, price);
    }
}

class Restaurant {
    private String name;
    private ArrayList<FoodItem> menu = new ArrayList<>();

    public Restaurant(String name) {
        this.name = name;
    }

    public void addFood(FoodItem food) {
        menu.add(food);
    }

    public String getName() {
        return name;
    }

    public void displayMenu() {
        System.out.println("\n--- " + name + " Menu ---");
        System.out.printf("%-5s %-25s %s%n",
                "ID", "Food Item", "Price");

        for (FoodItem food : menu) {
            food.display();
        }
    }

    public FoodItem findFood(int id) {
        for (FoodItem food : menu) {
            if (food.getId() == id) {
                return food;
            }
        }
        return null;
    }
}

class Customer {
    private String name;
    private String address;

    public Customer(String name, String address) {
        this.name = name;
        this.address = address;
    }

    public String getName() {
        return name;
    }

    public String getAddress() {
        return address;
    }
}

class Order {
    private Customer customer;
    private Restaurant restaurant;
    private ArrayList<FoodItem> cart = new ArrayList<>();
    private final double deliveryFee = 40.0;

    public Order(Customer customer, Restaurant restaurant) {
        this.customer = customer;
        this.restaurant = restaurant;
    }

    public void addItem(FoodItem food) {
        cart.add(food);
        System.out.println(food.getName() + " added to cart!");
    }

    public void showBill() {
        if (cart.isEmpty()) {
            System.out.println("Your cart is empty.");
            return;
        }

        double subtotal = 0;

        System.out.println("\n========== ORDER SUMMARY ==========");
        System.out.println("Customer: " + customer.getName());
        System.out.println("Address : " + customer.getAddress());
        System.out.println("Restaurant: " + restaurant.getName());
        System.out.println("-----------------------------------");

        for (FoodItem food : cart) {
            System.out.printf("%-25s Rs. %.2f%n",
                    food.getName(), food.getPrice());
            subtotal += food.getPrice();
        }

        System.out.println("-----------------------------------");
        System.out.printf("Subtotal     : Rs. %.2f%n", subtotal);
        System.out.printf("Delivery Fee : Rs. %.2f%n", deliveryFee);
        System.out.printf("Total        : Rs. %.2f%n",
                subtotal + deliveryFee);
        System.out.println("===================================");
    }

    public void confirmOrder() {
        if (cart.isEmpty()) {
            System.out.println("Add food items before ordering.");
            return;
        }

        showBill();
        System.out.println("\nOrder placed successfully!");
        System.out.println("Thank you for ordering with Foodie Express.");
    }
}

public class OnlineFoodDeliverySystem {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        Restaurant restaurant = new Restaurant("Foodie Express");

        restaurant.addFood(new FoodItem(1, "Veg Burger", 99));
        restaurant.addFood(new FoodItem(2, "Margherita Pizza", 199));
        restaurant.addFood(new FoodItem(3, "Veg Biryani", 149));
        restaurant.addFood(new FoodItem(4, "French Fries", 79));
        restaurant.addFood(new FoodItem(5, "Cold Coffee", 89));

        System.out.println("==================================");
        System.out.println("   ONLINE FOOD DELIVERY SYSTEM");
        System.out.println("         FOODIE EXPRESS");
        System.out.println("==================================");

        System.out.print("Enter your name: ");
        String name = sc.nextLine();

        System.out.print("Enter delivery address: ");
        String address = sc.nextLine();

        Customer customer = new Customer(name, address);

        System.out.println("\nWelcome, " + customer.getName() + "!");
        restaurant.displayMenu();

        Order order = new Order(customer, restaurant);

        while (true) {
            System.out.print(
                    "\nEnter food item ID to add (0 to finish): ");

            int id = sc.nextInt();

            if (id == 0) {
                break;
            }

            FoodItem selectedFood = restaurant.findFood(id);

            if (selectedFood != null) {
                order.addItem(selectedFood);
            } else {
                System.out.println("Invalid food item ID!");
            }
        }

        order.showBill();

        System.out.print("\nConfirm order? (1 = Yes, 2 = No): ");
        int choice = sc.nextInt();

        if (choice == 1) {
            order.confirmOrder();
        } else {
            System.out.println("Order cancelled.");
        }

        sc.close();
    }
}
