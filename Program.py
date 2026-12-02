# Smart Delivery Management System

# Classes


def fmt(n):
    """Show 3.0 as 3 and keep real decimals like 2.5."""
    return f"{n:g}"


class DeliveryAddress:
    """Holds the delivery address data."""

    def __init__(self, city, street, building_number):
        self.City = city
        self.Street = street
        self.BuildingNumber = building_number

    def GetFullAddress(self):
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    """A shipment with encapsulated fields and validation."""

    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self._trackingCode = trackingCode
        # Use the properties so validation also runs in the constructor
        self.Description = description
        self.Weight = weight
        self._deliveryFee = deliveryFee
        self.Destination = destination

    # TrackingCode: read-only from outside (no setter)
    @property
    def TrackingCode(self):
        return self._trackingCode

    # Description: read/write, must not be empty
    @property
    def Description(self):
        return self._description

    @Description.setter
    def Description(self, value):
        if value is None or str(value).strip() == "":
            raise ValueError("Description cannot be empty.")
        self._description = value

    # Weight: read/write, must be greater than 0
    @property
    def Weight(self):
        return self._weight

    @Weight.setter
    def Weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    # DeliveryFee: public getter, private-style setter (only used inside the class)
    @property
    def DeliveryFee(self):
        return self._deliveryFee

    def _set_delivery_fee(self, value):
        self._deliveryFee = value

    # Destination: plain public read/write attribute (set in __init__)

    # EstimatedCost: calculated, read-only
    @property
    def EstimatedCost(self):
        return self._deliveryFee + (self._weight * 5)

    def UpdateDeliveryFee(self, newFee):
        """Update the fee only when the new fee is greater than 0."""
        if newFee > 0:
            self._set_delivery_fee(newFee)

    def PrintShipment(self):
        print(f"---Tracking Code: {self.TrackingCode} Description: {self.Description} "
              f"Weight: {fmt(self.Weight)} KG Delivery Fee: {fmt(self.DeliveryFee)} EGP "
              f"Destination: {self.Destination.GetFullAddress()} "
              f"Estimated Cost: {fmt(self.EstimatedCost)} EGP")


class DeliveryCenter:
    """Stores up to 10 shipments in a private list of fixed size."""

    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * DeliveryCenter.CAPACITY

    # Indexer: read
    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < DeliveryCenter.CAPACITY:
            return self.__shipments[index]
        return None  # invalid index

    # Indexer: write (replace). Invalid index does nothing.
    def __setitem__(self, index, value):
        if isinstance(index, int) and 0 <= index < DeliveryCenter.CAPACITY:
            self.__shipments[index] = value

    def AddShipment(self, shipment):
        """Add to the first free slot. Returns False when the center is full."""
        for i in range(DeliveryCenter.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def read_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Invalid value, try again.")


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_non_empty(prompt):
    while True:
        value = input(prompt)
        if value.strip():
            return value
        print("This value cannot be empty.")


# main
def main():
    # Console Application Code
    center = DeliveryCenter()

    # Read three shipments from the user
    for i in range(1, 4):
        print(f"Enter Shipment {i} Data")
        code = read_non_empty("Tracking Code: ")
        description = read_non_empty("Description: ")
        weight = read_positive_float("Weight: ")
        fee = read_positive_float("Delivery Fee: ")
        city = read_non_empty("City: ")
        street = read_non_empty("Street: ")
        building = read_int("Building Number: ")

        address = DeliveryAddress(city, street, building)
        center.AddShipment(Shipment(code, description, weight, fee, address))
        print("\nShipment added successfully.\n")

    # Print the three shipments using the indexer
    print("--- All Shipments")
    for i in range(3):
        center[i].PrintShipment()
    print()

    # Search by tracking code
    code = input("Enter a tracking code to search: ")
    found = None
    for i in range(DeliveryCenter.CAPACITY):
        s = center[i]
        if s is not None and s.TrackingCode == code:
            found = s
            break
    if found is not None:
        print(f"Shipment found: {found.TrackingCode} - {found.Description}")
    else:
        print("Shipment not found")

    # DeliveryAddress copy behavior (class = reference type)
    print("\n===== DeliveryAddress copy demo =====")
    original = DeliveryAddress("Cairo", "Tahrir St", 10)
    copy = original          # copies the reference, not the object
    copy.City = "Alexandria"
    copy.BuildingNumber = 99
    print("Original:", original.GetFullAddress())
    print("Copy    :", copy.GetFullAddress())
    print("Both print the same because both variables point to the same object.")


main()
