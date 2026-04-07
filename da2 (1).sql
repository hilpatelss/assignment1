create database da2;
use da2;
create table hello(id int , name text, location varchar(15));
show databases;
show tables;
select * from hospital;


create table hh(name int(4)); 
insert into hh values (1236860);
select * from hh;
drop table hh;
select * from hello;
insert into hello(id , name) values (10,"shshhs");
delete from hello where id = 10;
DROP TABLE HELLO;
alter table hello modify location varchar(15) default 'ahemddabad';
insert into hello(id, name) values (10, "sami");
create table sami (id int , name  text, location varchar(15));
insert into sami(id, name) values(25,"Arryan");
select * from sami;

alter table sami modify location varchar(15) default "gujarat" ch check(id<10);
alter table sami modify id int check(id<=10);
alter table sami drop check sami_chk_1;


use da2;
show tables;
create view hh1 as
select date_of_interest, Case_count, Death_count from hospital where hospitalized_count>5 and hospitalized_count<10 ;

select AVG(Case_count) from (select * from hh
union
select * from hh1 order by Case_Count Desc) as full_table;

select count(*) from hh1;
select count(*) from hh
union
select count(*) from hh1 ;

select * from (select * from hh
union
select * from hh1 order by Case_Count Desc) as full_table;

create view v1 as
select case_count, count(*) as t1  from hh group by case_count;
create view v2 as
select case_count, count(*) as t2  from hh1 group by case_count;

select * from v2 right join v1 on v2.case_count= v1.case_count;

select * from v1 cross join v2;

select count(*) from v2;

select * from sami;
select * from hello;
update hello set id=25 where location="ahemddabad";
alter table hello rename column location to loc;

select * from sami right join hello on sami.id=hello.id;

select * from sami cross join hello;
DELIMITER $$
create trigger entry 
after insert on  hello
for each row
begin 
insert into sami(id,name, location) values (new.id, new.name,new.loc);
end $$
Delimiter ;

drop trigger entry;

select * from hello;


insert into hello(id ,name ,loc) values(100,"samir","surat");
delimiter $$
create procedure harshdeep(IN C INT)
Begin
	SELECT avg(HOSPITALIZED_COUNT) from hospital where Case_count=C
    UNION
	select SUM(HOSPITALIZED_COUNT) from hospital where Case_count=C;
End $$
delimiter ;
DROP PROCEDURE HARSHDEEP;
CALL HARSHDEEP(1);

DELIMITER $$
CREATE PROCEDURE SAMIR (IN VAL INT)
BEGIN
SELECT * FROM HELLO WHERE ID =VAL;
END $$
DELIMITER ;
CALL SAMIR (25);
DELIMITER $$

CREATE EVENT hospital_count_log_event
ON SCHEDULE EVERY 5 SECOND 
STARTS NOW()
DO
BEGIN
	INSERT INTO hospital_count_log (count, timestamp)
	SELECT COUNT(*), NOW() FROM HOSPITAL;
END$$

DELIMITER ;


CREATE TABLE hospital_count_log (count INT , timestamp datetime);

SELECT * FROM HOSPITAL_COUNT_LOG;

SELECT * FROM hOSPITAL;
INSERT INTO HOSPITAL(CASE_COUNT) VALUES (0),(100);

ALTER EVENT HOSPITAL_COUNT_LOG_EVENT dISABLE;
SELECT COUNT(*), NOW() FROM HOSPITAL;