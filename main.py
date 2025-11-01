from scripts.task_1 import EUVehicleFactory, USVehicleFactory
from scripts.task_2 import Library, LibraryManager


def main():
    print("Task 1: Vehicle Factory")
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    # Create a US car and start its engine
    vehicle1 = us_factory.create_car("Toyota", "Corolla")
    vehicle1.start_engine()

    # Create an EU motorcycle and start its engine
    vehicle2 = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")
    vehicle2.start_engine()

    print("\nTask 2: Library Management")
    library = Library()
    manager = LibraryManager(library)

    manager.add_book("Games of Thrones", "George R.R. Martin", "1996")
    manager.add_book("La vita è bella", "Roberto Benigni", "1997")
    print("Books in library after adding:")
    manager.show_books()
    manager.remove_book("Games of Thrones")
    print("Books in library after removing 'Games of Thrones':")
    manager.show_books()


if __name__ == "__main__":
    main()
