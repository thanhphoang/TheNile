from nile import get_distance, format_price, SHIPPING_PRICES
from test import test_function

# Define calculate_shipping_cost() here:
# unpack those tuples into from_lat, from_long, to_lat, and to_long
# Call get_distance(from_lat, from_long, to_lat, to_long) and save as distance
# get the shipping_rate by using the provided SHIPPING_PRICES dictionary and fetching the passed in as shipping_type
# calculate the price by multiplying the ditance by shipping_rate
# return the formatted price, created by calling the provided format_price() on the price itself
# give our function a default argument 'Overnight'
# calling test_function(calculate_shipping_cost)
def calculate_shipping_cost(from_coords, to_coords, shipping_type = 'Overnight'):
  from_lat, from_long = from_coords
  to_lat, to_long = to_coords
  distance = get_distance(*from_coords, *to_coords)
  shipping_rate = SHIPPING_PRICES[shipping_type]
  price = distance * shipping_rate
  return format_price(price)


# Test the function by calling 
test_function(calculate_shipping_cost)


# Define calculate_driver_cost() here
# create two new variables, cheapest_driver and cheapest_driver_price, set them both to None
# let iterate over every driver in drivers. Use a for loop
# check if the current driver is the cheapest driver, this likely means this is the first driver we have looked at
# In that case, set cheapest_driver equal to driver, then cheapest_driver_price equal price_for_driver
# In a Elif statement, check if price_for_driver is less than cheapest_driver_price
# this mean that our current driver is cheaper than the driver stored in cheapest_driver
# update cheapest_dirver to be equal to driver and update cheapest_driver_price to be equal to price_for_driver
def calculate_driver_cost(distance, *drivers):
  cheapest_driver = None
  cheapest_driver_price = None
  for driver in drivers:
    driver_time = driver.speed / distance
    price_for_driver = driver.salary * driver_time
    if cheapest_driver == None:
      cheapest_driver = driver
      cheapest_driver_price = price_for_driver
    elif price_for_driver < cheapest_driver_price:
      cheapest_driver = driver
      cheapest_driver_price = price_for_driver
  return cheapest_driver_price, cheapest_driver


# Test the function by calling 
test_function(calculate_driver_cost)

# Define calculate_money_made() here
# create a variable total_money_made. Iterate through every trip_id and trip in the trips dictionary
# calculate the trip revenue by trip.cost - trip.driver.cost
# Add up that sweet revenue by incremeting total_money_made by trip_revenue
def calculate_money_made(**trips):
  total_money_made = 0
  for trip_id, trip in trips.items():
    # Use.items() to iterate over pairs in a dictionary
    trip_revenue = trip.cost - trip.driver.cost
    total_money_made += trip_revenue
  return total_money_made

# Test the function by calling 
test_function(calculate_money_made)
