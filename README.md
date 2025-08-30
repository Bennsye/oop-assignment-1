OOP Assignment 1

This repository contains my solutions for Object-Oriented Programming Assignment 1. The work is divided into two activities that demonstrate class design, inheritance, and polymorphism in Python.

📂 Project Structure
oop_assignment_1/
│
├── class_design.py             # Activity 1: Custom class with inheritance
├── polymorphism_challenge.py   # Activity 2: Polymorphism with vehicles
└── README.md                   # This file (project documentation)

📝 Activity 1: Design Your Own Class

In this task, I created a Smartphone class with attributes like brand, model, and storage.
I also designed a subclass called GamingSmartphone which adds a GPU attribute.

Encapsulation: Data is stored inside the class as attributes.

Constructors: Each object is initialized with unique values.

Inheritance & Polymorphism: The GamingSmartphone overrides the display_info() method from the Smartphone class.

Run it with:

python class_design.py

📝 Activity 2: Polymorphism Challenge

Here, I built a Vehicle base class and then created subclasses (Car, Plane, Boat, Bicycle).
Each class implements the move() method differently:

Car → "Driving 🚗"

Plane → "Flying ✈️"

Boat → "Sailing 🚤"

Bicycle → "Pedaling 🚴"

Run it with:

python polymorphism_challenge.py