/*
SQLyog Community Edition- MySQL GUI v8.03 
MySQL - 5.5.20-log : Database - easylearn
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;

CREATE DATABASE /*!32312 IF NOT EXISTS*/`easylearn` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `easylearn`;

/*Data for the table `auth_group` */

/*Data for the table `auth_group_permissions` */

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can add permission',2,'add_permission'),(5,'Can change permission',2,'change_permission'),(6,'Can delete permission',2,'delete_permission'),(7,'Can add group',3,'add_group'),(8,'Can change group',3,'change_group'),(9,'Can delete group',3,'delete_group'),(10,'Can add user',4,'add_user'),(11,'Can change user',4,'change_user'),(12,'Can delete user',4,'delete_user'),(13,'Can add content type',5,'add_contenttype'),(14,'Can change content type',5,'change_contenttype'),(15,'Can delete content type',5,'delete_contenttype'),(16,'Can add session',6,'add_session'),(17,'Can change session',6,'change_session'),(18,'Can delete session',6,'delete_session'),(19,'Can add complaint',7,'add_complaint'),(20,'Can change complaint',7,'change_complaint'),(21,'Can delete complaint',7,'delete_complaint'),(22,'Can add doubts',8,'add_doubts'),(23,'Can change doubts',8,'change_doubts'),(24,'Can delete doubts',8,'delete_doubts'),(25,'Can add feedback',9,'add_feedback'),(26,'Can change feedback',9,'change_feedback'),(27,'Can delete feedback',9,'delete_feedback'),(28,'Can add login',10,'add_login'),(29,'Can change login',10,'change_login'),(30,'Can delete login',10,'delete_login'),(31,'Can add notes',11,'add_notes'),(32,'Can change notes',11,'change_notes'),(33,'Can delete notes',11,'delete_notes'),(34,'Can add review',12,'add_review'),(35,'Can change review',12,'change_review'),(36,'Can delete review',12,'delete_review'),(37,'Can add selected subject',13,'add_selectedsubject'),(38,'Can change selected subject',13,'change_selectedsubject'),(39,'Can delete selected subject',13,'delete_selectedsubject'),(40,'Can add student',14,'add_student'),(41,'Can change student',14,'change_student'),(42,'Can delete student',14,'delete_student'),(43,'Can add subject',15,'add_subject'),(44,'Can change subject',15,'change_subject'),(45,'Can delete subject',15,'delete_subject'),(46,'Can add tutor',16,'add_tutor'),(47,'Can change tutor',16,'change_tutor'),(48,'Can delete tutor',16,'delete_tutor');

/*Data for the table `auth_user` */

/*Data for the table `auth_user_groups` */

/*Data for the table `auth_user_user_permissions` */

/*Data for the table `django_admin_log` */

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values (1,'admin','logentry'),(3,'auth','group'),(2,'auth','permission'),(4,'auth','user'),(5,'contenttypes','contenttype'),(7,'myapp','complaint'),(8,'myapp','doubts'),(9,'myapp','feedback'),(10,'myapp','login'),(11,'myapp','notes'),(12,'myapp','review'),(13,'myapp','selectedsubject'),(14,'myapp','student'),(15,'myapp','subject'),(16,'myapp','tutor'),(6,'sessions','session');

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values (1,'contenttypes','0001_initial','2023-12-01 10:10:33'),(2,'auth','0001_initial','2023-12-01 10:10:33'),(3,'admin','0001_initial','2023-12-01 10:10:33'),(4,'admin','0002_logentry_remove_auto_add','2023-12-01 10:10:33'),(5,'contenttypes','0002_remove_content_type_name','2023-12-01 10:10:33'),(6,'auth','0002_alter_permission_name_max_length','2023-12-01 10:10:33'),(7,'auth','0003_alter_user_email_max_length','2023-12-01 10:10:34'),(8,'auth','0004_alter_user_username_opts','2023-12-01 10:10:34'),(9,'auth','0005_alter_user_last_login_null','2023-12-01 10:10:34'),(10,'auth','0006_require_contenttypes_0002','2023-12-01 10:10:34'),(11,'auth','0007_alter_validators_add_error_messages','2023-12-01 10:10:34'),(12,'auth','0008_alter_user_username_max_length','2023-12-01 10:10:34'),(13,'auth','0009_alter_user_last_name_max_length','2023-12-01 10:10:34'),(14,'myapp','0001_initial','2023-12-01 10:10:35'),(15,'sessions','0001_initial','2023-12-01 10:10:35'),(16,'myapp','0002_review_student','2023-12-07 05:34:25'),(17,'myapp','0003_auto_20231207_1424','2023-12-07 08:56:36');

/*Data for the table `django_session` */

/*Data for the table `myapp_complaint` */

insert  into `myapp_complaint`(`id`,`date`,`complaint`,`reply`,`type`,`LOGIN_id`) values (2,'2023-01-12','not visible','poopo','tutor',2),(3,'2023-12-09','asdads gjgg cbc','ok done','student',3);

/*Data for the table `myapp_doubts` */

insert  into `myapp_doubts`(`id`,`date`,`doubt`,`reply`,`STUDENT_id`,`SUB_LIST_id`) values (1,'2023-12-04','what is jvm','java virtual machine',1,1),(3,'2023-12-03','what is py in python programming','its an extention',2,3);

/*Data for the table `myapp_feedback` */

insert  into `myapp_feedback`(`id`,`date`,`feedback`,`type`,`LOGIN_id`) values (1,'2023-01-12','good','student',3);

/*Data for the table `myapp_login` */

insert  into `myapp_login`(`id`,`username`,`password`,`type`) values (1,'admin','admin','admin'),(2,'seban','seban','tutor'),(3,'ann','ann','tutor'),(4,'nikhil','nikhil','rejected');

/*Data for the table `myapp_notes` */

insert  into `myapp_notes`(`id`,`date`,`title`,`file`,`SUB_LIST_id`) values (1,'0000-00-00','Java','interface',1),(3,'0000-00-00','Python','datatypes',1),(4,'0000-00-00','HTML','arrays',3);

/*Data for the table `myapp_review` */

insert  into `myapp_review`(`id`,`date`,`rating`,`review`,`TUTOR_id`,`STUDENT_id`) values (1,'2023-12-07','4.7','excellent',1,1),(2,'2023-12-06','3.9','good',2,1),(3,'2023-12-05','4.3','excellent',3,1);

/*Data for the table `myapp_selectedsubject` */

insert  into `myapp_selectedsubject`(`id`,`SUBJECT_id`,`TUTOR_id`) values (1,3,2),(2,3,1),(3,4,2);

/*Data for the table `myapp_student` */

insert  into `myapp_student`(`id`,`name`,`email`,`phone`,`gender`,`LOGIN_id`) values (1,'Ann M','gmail.com',123456,'F',1),(2,'Aynron','aynron@gmail.com',789456,'M',2),(3,'Edwin','edwin@gmail.com',456963,'M',3),(4,'Shibu','shibu@gmail.com',741963,'M',4);

/*Data for the table `myapp_subject` */

insert  into `myapp_subject`(`id`,`subject`) values (1,'Java'),(3,'Python'),(4,'HTML');

/*Data for the table `myapp_tutor` */

insert  into `myapp_tutor`(`id`,`name`,`email`,`phone`,`experience`,`qualification`,`image`,`LOGIN_id`) values (1,'seban','seban232gmail.com',64672,'2yr','10','ttt',2),(2,'ann','ann23@gmail.com',46373,'2yr','10','yss',3),(3,'nikhil','nikhil2@gmail.com',363744,'2yr','10','hshu',4);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
