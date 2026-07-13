# Filtering Data in SQL

Filtering data in SQL is a fundamental operation that allows you to narrow down the result set of a query based on specific conditions.

## Basic Syntax

The basic syntax for filtering data in SQL is as follows:

```sql
SELECT * FROM table_name WHERE condition;
```

## Example

Let's say we have a table called `customers` with the following columns: `CustomerID`, `Name`, and `Country`. We want to retrieve all customers from Brazil.

```sql
SELECT * FROM customers WHERE Country = 'Brazil';
```

This query will return all rows from the `customers` table where the `Country` column has the value 'Brazil'.