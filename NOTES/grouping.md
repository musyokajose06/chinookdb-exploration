# Grouping Data in SQL

Grouping data in SQL is a powerful feature that allows you to aggregate results based on one or more columns. This is particularly useful when you want to summarize data and perform calculations on groups of rows.

## Basic Syntax

The basic syntax for grouping data in SQL is as follows:

```sql
SELECT column1, aggregate_function(column2)
FROM table_name
GROUP BY column1;
```

## Example

Let's say we have a table called `customers` with the following columns: `CustomerID`, `Name`, and `Country`. We want to count the number of customers in each country.

```sql
SELECT Country, COUNT(*) AS CustomerCount
FROM customers
GROUP BY Country;
```

This query will return a list of countries along with the number of customers in each country.

## HAVING Clause

The `HAVING` clause is used to filter groups after the `GROUP BY` operation has been performed. It is similar to the `WHERE` clause but is applied to grouped data.

### Example

To find countries with more than 5 customers:

```sql
SELECT Country, COUNT(*) AS CustomerCount
FROM customers
GROUP BY Country
HAVING COUNT(*) > 5;
```

This query will return only those countries where the customer count is greater than 5.