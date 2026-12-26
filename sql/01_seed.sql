CREATE ROLE helpdesk_ro LOGIN PASSWORD 'helpdesk_ro';
CREATE TABLE employees (
  employee_id text PRIMARY KEY,
  display_name text NOT NULL,
  leave_days integer NOT NULL CHECK (leave_days >= 0),
  department text NOT NULL
);
INSERT INTO employees VALUES
 ('E102','Alex Morgan',12,'Engineering'),
 ('E103','Jamie Lee',7,'People'),
 ('E104','Sam Rivera',18,'IT');
GRANT CONNECT ON DATABASE helpdesk TO helpdesk_ro;
GRANT USAGE ON SCHEMA public TO helpdesk_ro;
GRANT SELECT ON employees TO helpdesk_ro;
ALTER ROLE helpdesk_ro SET default_transaction_read_only = on;
