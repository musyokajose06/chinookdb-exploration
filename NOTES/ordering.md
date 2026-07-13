# Ordering Results in SQL

Ordering results in SQL is a common operation that allows you to sort the rows returned by a query based on one or more columns.

## Basic Syntax

The basic syntax for ordering results in SQL is as follows:

```sql
SELECT * FROM table_name ORDER BY column_name [ASC|DESC];
```

## Example

Let's say we have a table called `customers` with the following columns: `CustomerID`, `Name`, and `Country`. We want to retrieve all customers and sort them by name in ascending order.

```sql
SELECT * FROM customers ORDER BY Name ASC;
```

This query will return all rows from the `customers` table sorted by the `Name` column in ascending order.

To sort in descending order, you can use the `DESC` keyword:

```sql
SELECT * FROM customers ORDER BY Name DESC;
```

This query will return all rows from the `customers` table sorted by the `Name` column in descending order.