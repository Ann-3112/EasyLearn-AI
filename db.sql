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

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values (1,'Can add log entry',1,'add_logentry'),(2,'Can change log entry',1,'change_logentry'),(3,'Can delete log entry',1,'delete_logentry'),(4,'Can add permission',2,'add_permission'),(5,'Can change permission',2,'change_permission'),(6,'Can delete permission',2,'delete_permission'),(7,'Can add group',3,'add_group'),(8,'Can change group',3,'change_group'),(9,'Can delete group',3,'delete_group'),(10,'Can add user',4,'add_user'),(11,'Can change user',4,'change_user'),(12,'Can delete user',4,'delete_user'),(13,'Can add content type',5,'add_contenttype'),(14,'Can change content type',5,'change_contenttype'),(15,'Can delete content type',5,'delete_contenttype'),(16,'Can add session',6,'add_session'),(17,'Can change session',6,'change_session'),(18,'Can delete session',6,'delete_session'),(19,'Can add complaint',7,'add_complaint'),(20,'Can change complaint',7,'change_complaint'),(21,'Can delete complaint',7,'delete_complaint'),(22,'Can add doubts',8,'add_doubts'),(23,'Can change doubts',8,'change_doubts'),(24,'Can delete doubts',8,'delete_doubts'),(25,'Can add feedback',9,'add_feedback'),(26,'Can change feedback',9,'change_feedback'),(27,'Can delete feedback',9,'delete_feedback'),(28,'Can add login',10,'add_login'),(29,'Can change login',10,'change_login'),(30,'Can delete login',10,'delete_login'),(31,'Can add notes',11,'add_notes'),(32,'Can change notes',11,'change_notes'),(33,'Can delete notes',11,'delete_notes'),(34,'Can add review',12,'add_review'),(35,'Can change review',12,'change_review'),(36,'Can delete review',12,'delete_review'),(37,'Can add selected subject',13,'add_selectedsubject'),(38,'Can change selected subject',13,'change_selectedsubject'),(39,'Can delete selected subject',13,'delete_selectedsubject'),(40,'Can add student',14,'add_student'),(41,'Can change student',14,'change_student'),(42,'Can delete student',14,'delete_student'),(43,'Can add subject',15,'add_subject'),(44,'Can change subject',15,'change_subject'),(45,'Can delete subject',15,'delete_subject'),(46,'Can add tutor',16,'add_tutor'),(47,'Can change tutor',16,'change_tutor'),(48,'Can delete tutor',16,'delete_tutor'),(49,'Can add my subject',17,'add_mysubject'),(50,'Can change my subject',17,'change_mysubject'),(51,'Can delete my subject',17,'delete_mysubject'),(52,'Can add uploads',18,'add_uploads'),(53,'Can change uploads',18,'change_uploads'),(54,'Can delete uploads',18,'delete_uploads');

/*Data for the table `auth_user` */

/*Data for the table `auth_user_groups` */

/*Data for the table `auth_user_user_permissions` */

/*Data for the table `django_admin_log` */

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values (1,'admin','logentry'),(3,'auth','group'),(2,'auth','permission'),(4,'auth','user'),(5,'contenttypes','contenttype'),(7,'myapp','complaint'),(8,'myapp','doubts'),(9,'myapp','feedback'),(10,'myapp','login'),(17,'myapp','mysubject'),(11,'myapp','notes'),(12,'myapp','review'),(13,'myapp','selectedsubject'),(14,'myapp','student'),(15,'myapp','subject'),(16,'myapp','tutor'),(18,'myapp','uploads'),(6,'sessions','session');

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values (1,'contenttypes','0001_initial','2023-12-01 10:10:33'),(2,'auth','0001_initial','2023-12-01 10:10:33'),(3,'admin','0001_initial','2023-12-01 10:10:33'),(4,'admin','0002_logentry_remove_auto_add','2023-12-01 10:10:33'),(5,'contenttypes','0002_remove_content_type_name','2023-12-01 10:10:33'),(6,'auth','0002_alter_permission_name_max_length','2023-12-01 10:10:33'),(7,'auth','0003_alter_user_email_max_length','2023-12-01 10:10:34'),(8,'auth','0004_alter_user_username_opts','2023-12-01 10:10:34'),(9,'auth','0005_alter_user_last_login_null','2023-12-01 10:10:34'),(10,'auth','0006_require_contenttypes_0002','2023-12-01 10:10:34'),(11,'auth','0007_alter_validators_add_error_messages','2023-12-01 10:10:34'),(12,'auth','0008_alter_user_username_max_length','2023-12-01 10:10:34'),(13,'auth','0009_alter_user_last_name_max_length','2023-12-01 10:10:34'),(14,'myapp','0001_initial','2023-12-01 10:10:35'),(15,'sessions','0001_initial','2023-12-01 10:10:35'),(16,'myapp','0002_review_student','2023-12-07 05:34:25'),(17,'myapp','0003_auto_20231207_1424','2023-12-07 08:56:36'),(18,'myapp','0004_auto_20231221_1057','2023-12-21 05:28:02'),(19,'myapp','0005_auto_20231221_1404','2023-12-21 08:35:02'),(20,'myapp','0006_mysubject','2024-01-22 05:00:14'),(21,'myapp','0007_auto_20240122_1236','2024-01-22 07:06:54'),(22,'myapp','0008_uploads','2024-01-31 10:31:54');

/*Data for the table `django_session` */

insert  into `django_session`(`session_key`,`session_data`,`expire_date`) values ('3c0rjb6tg0uweng65karqttdvak7sysy','MDJjMmQzZmQ0ODkxMjhmMjAyMGQ4ODMyMmNhYjA3ZWJjNjM5MTQ0MTp7ImxpZCI6MTd9','2024-02-14 09:29:10');

/*Data for the table `myapp_complaint` */

insert  into `myapp_complaint`(`id`,`date`,`complaint`,`reply`,`type`,`LOGIN_id`) values (2,'2023-01-12','not visible','rge','tutor',2),(3,'2023-12-09','asdads gjgg cbc','pending','student',3),(4,'2023-12-21','tgrf','pending','tutor',5),(5,'2023-12-21','sdsf\r\n','pending','tutor',8),(6,'2024-01-04','qewyeuru','pending','tutor',8),(7,'2024-01-04','34tq3tsgew34','pending','tutor',8),(8,'2024-01-23','dff\r\n','pending','student',17),(9,'2024-01-23','jhj','pending','student',17),(10,'2024-01-23','h','pending','student',17),(11,'2024-01-23','hii','pending','student',17),(12,'2024-01-23','hii','pending','student',17);

/*Data for the table `myapp_doubts` */

insert  into `myapp_doubts`(`id`,`date`,`doubt`,`reply`,`STUDENT_id`,`SUB_LIST_id`) values (1,'2024-01-22','bllj','pending',5,2),(2,'2024-01-22','bllj','pending',5,2),(3,'2024-01-22','sdfwsd','pending',5,2),(4,'2024-01-22','blaji','pending',5,2),(5,'2024-01-22','dfbgh','pending',5,2),(6,'2024-01-22','hn','pending',5,2),(7,'2024-01-22','jgm','pending',5,2),(8,'2024-01-23','ds','pending',5,2);

/*Data for the table `myapp_feedback` */

insert  into `myapp_feedback`(`id`,`date`,`feedback`,`type`,`LOGIN_id`) values (1,'2023-01-12','good','student',3),(2,'2023-12-21','tjtyk','tutor',5),(3,'2023-12-21','huh\r\n','tutor',5),(4,'2023-12-21','kmm','tutor',5),(5,'2023-12-21','.mh vv;k.\r\n','tutor',8),(6,'2023-12-21','studying techniques made easy ','tutor',5),(7,'2024-01-04','rthdfjtdj','tutor',8),(8,'2024-01-22','good one','tutor',5),(9,'2024-01-22','sryedtjudtg','student',17),(10,'2024-01-22','thrrt','student',17),(11,'2024-01-22','dweweffe','student',17),(12,'2024-01-22','yuky','student',17),(13,'2024-01-22','yuky','student',17),(14,'2024-01-22','rhr','student',17),(15,'2024-01-22','sdsd','student',17),(16,'2024-01-22','nigesh','student',17),(17,'2024-01-22','wdwd','student',17),(18,'2024-01-23','lkjhhf','student',17);

/*Data for the table `myapp_login` */

insert  into `myapp_login`(`id`,`username`,`password`,`type`) values (1,'admin','admin','admin'),(2,'seban','seban','tutor'),(3,'ann','ann','tutor'),(4,'nikhil','nikhil','rejected'),(5,'ann@gmail.com','ann','tutor'),(6,'ann@gmail.com','nik','tutor'),(7,'ann@gmail.com','','tutor'),(8,'mariya@gmail.com','mariya','tutor'),(9,'gs@gmail.com','nik','tutor'),(10,'gs@gmail.com','nikkkk','tutor'),(11,'james@gmail.com','james','tutor'),(12,'abc@gmail.com','abc1234','tutor'),(13,'shibu123@gmail.com','shibu','tutor'),(14,'baby123@gmail.com','baby','tutor'),(15,'dvsdv','dsvdsv','student'),(16,'dvsdv','dsvdsv','student'),(17,'st','11','student');

/*Data for the table `myapp_mysubject` */

insert  into `myapp_mysubject`(`id`,`STUDENT_id`,`SELECTED_SUBJECT_id`) values (5,5,2);

/*Data for the table `myapp_notes` */

insert  into `myapp_notes`(`id`,`date`,`title`,`file`,`SUB_LIST_id`) values (1,'2024-01-22','admin','/static/image/20240122-141248.pdf',2);

/*Data for the table `myapp_review` */

insert  into `myapp_review`(`id`,`date`,`rating`,`review`,`TUTOR_id`,`STUDENT_id`) values (1,'2023-12-07','4','excellent',1,1),(2,'2023-12-06','3','good',2,1),(3,'2023-12-05','4','excellent',3,1),(4,'2024-01-23','2','ktyk',1,5),(5,'2024-01-23','4','chiiper',1,5),(6,'2024-01-23','3','good',1,5);

/*Data for the table `myapp_selectedsubject` */

insert  into `myapp_selectedsubject`(`id`,`SUBJECT_id`,`TUTOR_id`) values (1,13,4),(2,12,1);

/*Data for the table `myapp_student` */

insert  into `myapp_student`(`id`,`name`,`email`,`phone`,`gender`,`LOGIN_id`) values (1,'Ann M','gmail.com',123456,'F',1),(2,'Aynron','aynron@gmail.com',789456,'M',2),(3,'Edwin','edwin@gmail.com',456963,'M',3),(4,'Shibu','shibu@gmail.com',741963,'M',4),(5,'anna','ann@gmail.com',3445,'F',17);

/*Data for the table `myapp_subject` */

insert  into `myapp_subject`(`id`,`subject`) values (12,'java'),(13,'maths');

/*Data for the table `myapp_tutor` */

insert  into `myapp_tutor`(`id`,`name`,`email`,`phone`,`experience`,`qualification`,`image`,`LOGIN_id`) values (1,'seban','seban232gmail.com',64672,'2yr','10','ttt',2),(2,'ann','ann23@gmail.com',46373,'2yr','10','yss',3),(3,'nikhil','nikhil2@gmail.com',363744,'2yr','10','hshu',4),(4,'Mariya','mariya@gmail.com',9876543121,'6 yr','blllnlnpsa','/static/image/20231221-095226.jpg',5),(5,'nik','ann@gmail.com',1234567890,'5 yr','dda','/static/image/20231220-130339.jpg',6),(6,'nik','ann@gmail.com',1234567890,'5 yr','dda','/static/image/20231220-130510.jpg',7),(7,'Mariya','mariya@gmail.com',9876543121,'8 yr','blllnlnpsa','/static/image/20231221-095506.jpg',8),(8,'nik','gs@gmail.com',72254,'6 yr','890-78;lk','/static/image/20240104-152122.jpg',9),(9,'nikkkk','gs@gmail.com',72254,'6 yr','890-78;lk','/static/image/20240104-152229.jpg',10),(10,'james','james@gmail.com',75395146,'8 yr','efewff','/static/image/20240110-211441.jpg',11),(11,'Abc','abc@gmail.com',656852753,'1yr','+2','/static/image/20240111-153721.jpg',12),(12,'Shibu','shibu123@gmail.com',8954612375,'2yrs','Degree','/static/image/20240115-113737.jpg',13),(13,'Baby','baby123@gmail.com',8945123675,'1yr','+2','/static/image/20240115-115703.jpg',14);

/*Data for the table `myapp_uploads` */

insert  into `myapp_uploads`(`id`,`voicefilename`,`qafilename`,`date`,`LOGIN_id`) values (1,'/media/recording/20240131160409.mp3','/media/QnA/1706697227.1844444.docx','2024-01-31',17),(2,'/media/recording/20240131160542.mp3','/media/QnA/1706697314.692643.docx','2024-01-31',17),(3,'/media/recording/20240131160915.mp3','/media/QnA/1706697535.3720386.docx','2024-01-31',17),(4,'/media/recording/20240131161525.mp3','/media/QnA/1706697906.4610114.docx','2024-01-31',17),(5,'/media/recording/20240131161821.mp3','/media/QnA/1706698068.383531.docx','2024-01-31',17),(6,'/media/recording/20240131163417.mp3','/media/QnA/1706699029.2901404.docx','2024-01-31',17),(7,'/media/recording/20240131164403.mp3','/media/QnA/1706699617.6993253.docx','2024-01-31',17),(8,'/static/recording/20240131164614.mp3','/media/QnA/1706699751.3541036.docx','2024-01-31',17);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
