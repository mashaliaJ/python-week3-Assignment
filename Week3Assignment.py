# A simple Python script to calculate the final price after a discount.

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage to apply.

    Returns:
        float: The final price after the discount, or the original price
               if the discount is less than 20%.
    """
    # Check if the discount is 20% or greater.
    if discount_percent >= 20:

        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:

        return price



if __name__ == "__main__":
    try:
        # Prompt the user for the original price.
        original_price_input = input("Enter the original price of the item: ")
        original_price = float(original_price_input)


        discount_percent_input = input("Enter the discount percentage: ")
        discount_percent = float(discount_percent_input)


        final_price = calculate_discount(original_price, discount_percent)

        if abs(final_price - original_price) > 0.001:
            print(f"\nDiscount applied! The final price is: ${final_price:.2f}")
        else:
            print(f"\nNo discount was applied. The original price is: ${original_price:.2f}")

    except ValueError:
        print("\nInvalid input. Please enter valid numbers for the price and discount.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")