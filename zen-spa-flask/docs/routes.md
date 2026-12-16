# Routes and filters (documentation of stage 2)

USER MANAGEMENT (second RESTful resource)

GET /usuarios/
CRUD action: READ (list)
Description: Lists all users. Renders usuarios/list.html

GET /usuarios/new
CRUD action: CREATE (form)
Description: New user form

POST /usuarios/
CRUD action: CREATE
Description: Called by the previous form to create a user. Redirects to /usuarios

GET /usuarios/<id>
CRUD action: READ (detail)
Description: Shows a user. Renders usuarios/show.html

GET /usuarios/<id>/edit
CRUD action: UPDATE (form)
Description: Edit user form. Renders usuarios/edit.html

PUT /usuarios/<id>
CRUD action: UPDATE
Description: Called by the previous form to edit a user. Redirects to /usuarios

DELETE /usuarios/<id>/
CRUD action: DELETE
Description: Called by the "Delete" button in list.html. Deletes the user

==================================================
SEARCH FILTERS

The filters are implemented on this route:

GET /masajes/

Available filters:

Filter by name
Searches massages whose name contains the text entered (case insensitive).

Filter by price range
Selector with these options:

Under 100€

Between 100€ and 120€

Over 120€

The filters are sent with the GET method and the server returns the filtered list rendered with Jinja2.

==================================================
TECHNICAL NOTES

To generate ids when creating massages and users, instead of adding 1 to the size of the array, I look for the largest id and add 1, because using only the size of the array caused problems such as giving the same id to two different objects.
