create database pharmacy_db;
use pharmacy_db;

create table suppliers(
supplier_id int primary key not null,
supplier_name varchar(50) not null,
contact varchar(100),
email varchar(50) not null ,
address varchar(100) not null,
city varchar(50) not null);

create table medicines(
medicine_id int primary key not null,
name varchar(50) not null,
category varchar(50) not null,
manufacturer varchar (50) not null,
batch_no varchar(50) not null,
expiry_date date not null,
price decimal (10,2),
stock_quantity int not null,
supplier_id int not null,
foreign key (supplier_id) references suppliers(supplier_id));

create table orders(
order_id int primary key not null,
medicine_id int not null,
supplier_id int not null,
quantity int not null,
order_date date,
foreign key (medicine_id) references medicines(medicine_id),
foreign key (supplier_id) references suppliers(supplier_id));

create table alerts(
alert_id int primary key not null,
medicine_id int not null,
alert_type varchar(50) not null,
message varchar(100),
alert_date date,
status varchar(50),
foreign key (medicine_id) references medicines(medicine_id));

create table authentication(
user_id int primary key not null,
full_name varchar(100) not null,
username varchar(100) not null,
password varchar(100) not null,
role varchar(50) not null,
email varchar(50));