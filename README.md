# Overview

When we have a local store we normally attempt to contact with providers and get the inventory steady for the action. The inventoring is sometimes tricky, and not to overseeing it is always 
a weightstone for the business economy. 

This app is intended to ease the inventoring actions of an enterprise by allowing the following features:

* Track the whole inventory, product by product, quantity by quantity.
* Set alerts when a product is reaching stock limit.
* Set alerts to prevent compulsive purchasing.
* Generate printable QR codes for a local store.
* Scan & associate QR codes for new stock entries.

This App is in its alpha version, a showcase of how this ERP works, aiming normally to local businesses. 

## Admin features

An admin can actually do several things with the desktop application. The following statements are true for the admin:
* Can add new users.
* Can edit existing users, including (him/her)self.
* Can erase existing users data.
* Can create new records of products.
* Can update the existence of products.
* Can erase a record of a product.

## User features

An user can actually do the administration of the local storage. The following statements are true for the user:
* Can add new records of products.
* Can update new records of products.
* Can update his/her personal information.

## Functional Requirements

* FR #1 | User Login → The system must provide a login functionality to correctly redirect an admin or an user. 
* FR #2 | User Configurations → The system must provide an interface where an user can change it's personal information (even the login credentials) and update them in the database.
* FR #3 | New user registering → The system must provide a new user tab with a form to register a new user. The information must be stored in the database.
* FR #4 | Products Tab → The system must provide a products showcase in order to show, add, update or delete products.

## Non-Functional Requirements

* NFR #1 | Eficiency → The system must be eficient in order to process data. 
* NFR #2 | Security → Personal information must be hashed and be up to date with the data protectioning policies.
* NFR #3 | Access → The app must be polished to be accesible to everyone.
* NFR #4 | Availability → The system must be available in atleast a 98% of the times.

# Future updates comming down in v1.1 

## Web SPA Dashboard
A Web Dashboard with real time metrics to show at every moment the real stockage!

- The web Dashboard will consume the server API in order to fetch real time data with an updating service.
