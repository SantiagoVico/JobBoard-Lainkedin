-- MySQL dump 10.13  Distrib 8.1.0, for Linux (x86_64)
--
-- Host: localhost    Database: lainkedin
-- ------------------------------------------------------
-- Server version	8.1.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `SKILLS`
--

DROP TABLE IF EXISTS `SKILLS`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `SKILLS` (
  `id_skill` int NOT NULL AUTO_INCREMENT,
  `skill` varchar(50) DEFAULT NULL,
  `checked` varchar(3) DEFAULT NULL,
  PRIMARY KEY (`id_skill`)
) ENGINE=InnoDB AUTO_INCREMENT=36 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `SKILLS`
--

LOCK TABLES `SKILLS` WRITE;
/*!40000 ALTER TABLE `SKILLS` DISABLE KEYS */;
INSERT INTO `SKILLS` VALUES (1,'JavaScript','yes'),(2,'Python','yes'),(3,'Java','yes'),(4,'SQL','yes'),(5,'HTML','yes'),(6,'CSS','yes'),(7,'React','yes'),(8,'Node.js','yes'),(9,'Git','yes'),(10,'AWS','yes'),(31,'Mysql','no'),(32,'C','no'),(33,'MariaDB','no'),(34,'Drive','no'),(35,'Unreal Engine 5','no');
/*!40000 ALTER TABLE `SKILLS` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `advertisement`
--

DROP TABLE IF EXISTS `advertisement`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `advertisement` (
  `id_adv` int NOT NULL AUTO_INCREMENT,
  `title` varchar(100) DEFAULT NULL,
  `begining_date` date DEFAULT NULL,
  `post_date` date DEFAULT NULL,
  `location` varchar(100) DEFAULT NULL,
  `id_company` int DEFAULT NULL,
  `description` varchar(500) DEFAULT NULL,
  `min_salary` int DEFAULT NULL,
  `max_salary` int DEFAULT NULL,
  `skills_needed` varchar(100) DEFAULT NULL,
  `job_title` varchar(50) DEFAULT NULL,
  `id_owner` int DEFAULT NULL,
  `working_time` int DEFAULT NULL,
  `advantages` varchar(100) DEFAULT NULL,
  `checked` varchar(3) DEFAULT NULL,
  `error_message` varchar(100) DEFAULT NULL,
  `contract_TYPE` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id_adv`)
) ENGINE=InnoDB AUTO_INCREMENT=82 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `advertisement`
--

LOCK TABLES `advertisement` WRITE;
/*!40000 ALTER TABLE `advertisement` DISABLE KEYS */;
INSERT INTO `advertisement` VALUES (71,'Data engineer (F/H)','2025-10-01','2025-10-13','Paris',NULL,'Come to our awesome company comp1. You need to be rigorous.',NULL,NULL,'SQL, Java','Data engineer',23,NULL,NULL,'yes',NULL,'CDI'),(72,'Full stack dev (F/H)','2025-11-01','2025-10-13','Belfort',NULL,'Come to our awesome company comp1. You need to be creative.',NULL,NULL,'Java, C','Full stack dev',23,NULL,NULL,'yes',NULL,'Stage'),(73,'Web dev (F/H)','2025-12-01','2025-10-13','Strasbourg',NULL,'Come to our awesome company comp1. You need to be polyvalent.',NULL,NULL,'Node.js, JavaScript','Web dev',23,NULL,NULL,'yes',NULL,'Apprenticeship'),(74,'Data engineer (F/H)','2025-12-01','2025-10-13','Strasbourg',NULL,'Come to our awesome company comp2! you need to be polyvalent.',NULL,NULL,'React, SQL','Data engineer',24,NULL,NULL,'yes',NULL,'Work-study'),(75,'Full stack dev (F/H)','2025-10-01','2025-10-13','Belfort',NULL,'Come to our company comp2. you need to be polyvalent.',NULL,NULL,'C, Java','Full stack dev',24,NULL,NULL,'yes',NULL,'Part-time'),(77,'Data engineer (F/H)','2025-10-01','2025-10-13','Troyes',NULL,'Come to our wonderful company comp3! You need to have leadership.',NULL,NULL,'MariaDB, AWS','Data engineer',25,NULL,NULL,'yes',NULL,'Work-study'),(78,'IA engineer (F/H)','2025-11-01','2025-10-13','Bordeaux',NULL,'Come to our awesome company comp3! you need to be social.',NULL,NULL,'AWS, Python','IA Engineer',25,NULL,NULL,'yes',NULL,'CDD'),(79,'Dev cloud (F/H)','2026-01-01','2025-10-13','Saint Dizier',NULL,'Come to our awesome company comp3! you need to be smart.',NULL,NULL,'AWS, Drive','Dev cloud',25,NULL,NULL,'yes',NULL,'CDI'),(80,'Game designer (F/H)','2025-10-01','2025-10-14','Sochaux',NULL,'Come to our awesome company! You need to know teamwork.',1600,1800,'Unreal Engine 5','Game designer ',23,NULL,NULL,'yes',NULL,'CDI'),(81,'Administrateur reseau (H/F)','2025-10-01','2025-10-14','Montpellier',NULL,'Come in our awesome company. You need to be autonomous.',1600,1800,'Python','Administrateur Reseau',23,NULL,NULL,'No',NULL,'CDI');
/*!40000 ALTER TABLE `advertisement` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `company`
--

DROP TABLE IF EXISTS `company`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `company` (
  `id_comp` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) DEFAULT NULL,
  `field_area` varchar(100) DEFAULT NULL,
  `size` int DEFAULT NULL,
  `description` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`id_comp`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `company`
--

LOCK TABLES `company` WRITE;
/*!40000 ALTER TABLE `company` DISABLE KEYS */;
/*!40000 ALTER TABLE `company` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `jobapp`
--

DROP TABLE IF EXISTS `jobapp`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `jobapp` (
  `id_jobapp` int NOT NULL AUTO_INCREMENT,
  `id_people` int DEFAULT NULL,
  `id_adv` int DEFAULT NULL,
  PRIMARY KEY (`id_jobapp`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobapp`
--

LOCK TABLES `jobapp` WRITE;
/*!40000 ALTER TABLE `jobapp` DISABLE KEYS */;
INSERT INTO `jobapp` VALUES (1,27,80);
/*!40000 ALTER TABLE `jobapp` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `user`
--

DROP TABLE IF EXISTS `user`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(50) DEFAULT NULL,
  `lastname` varchar(50) DEFAULT NULL,
  `email` varchar(50) DEFAULT NULL,
  `skills` varchar(100) DEFAULT NULL,
  `start_date` date DEFAULT NULL,
  `contract_type` varchar(50) DEFAULT NULL,
  `job_wanted` varchar(50) DEFAULT NULL,
  `type_user` varchar(5) DEFAULT NULL,
  `public_id` varchar(50) DEFAULT NULL,
  `cv` longblob,
  `date_creation` date DEFAULT NULL,
  `checked` varchar(3) DEFAULT NULL,
  `password` varchar(500) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=30 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (22,'admin','admin','admin@admin.com',NULL,NULL,NULL,NULL,'admin','e0e9e40a-11b7-4c18-8803-38012bfe1a19',NULL,'2025-10-13','no','scrypt:32768:8:1$EFD3gpobZ4MfXXYd$b042287abcae56482c52d61f0e2b6485dce69034c04b5ec2fd8ab11c18bc1fe65d8c8dfe36c3b19b33763111eab6d6f453e48a0553f406550d4b896379077eb3'),(23,'comp1','comp1','comp1@comp1.com',NULL,NULL,NULL,NULL,'comp','897efe72-41e4-42c7-a63a-717447ec7a76',NULL,'2025-10-13','no','scrypt:32768:8:1$5GViUR7IHzYif9uP$6bc95a74c05867c18dcd5d3fa733178b47d7e070d5d09693ff88cde84b34d8a6577c900d88de5866ddc42757eb2c5c2ca41fa7381fc54fb4bef23ba99eb5b94c'),(24,'comp2','comp2','comp2@comp2.com',NULL,NULL,NULL,NULL,'comp','9783a186-a3dc-45c7-b2b9-cb6556f174eb',NULL,'2025-10-13','no','scrypt:32768:8:1$xCqPJKL6CiwSXQtc$b38dda36fbc3cf738a62a0d5eda6ac3cde16c2378267fd2f05d21752eea0207823db3114f5b1e7bc3f9d751b80574b2d10d4a1cd26576d5e39baad84291afa46'),(25,'comp3','comp3','comp3@comp3.com',NULL,NULL,NULL,NULL,'comp','28eb71ec-a9ff-4f45-be89-2ff09098b30d',NULL,'2025-10-13','no','scrypt:32768:8:1$g0klXHDYXNkVLL1y$0cc1b288e670d8ff447dc7acc05e79d90a42ef66f8e42a412be70372e59010afb9c08bf4eb43eb4e2a8d086ef18c490de8003321b6df4ee32cd89dc3a74d917f'),(27,'user','user','user@user.com',NULL,NULL,NULL,NULL,NULL,'8cfa5c9f-31d1-48ae-9d1a-8e28b85a63f4',NULL,'2025-10-13','no','scrypt:32768:8:1$DyC0zBfraP3CiCBz$9c0ddf5f0d3fd4503af26a8b914eb75fc97be32cfecc2bd25dabfef6fea7cb85e041cbbceffda0aa1b34a7df2547757b6c257ec445d056afd2a1c787f2e1402a'),(28,'user2','user2','user2@user2.com',NULL,NULL,NULL,NULL,NULL,'1bf7155e-4f4b-4463-b2b1-26567f65c71d',NULL,'2025-10-13','no','scrypt:32768:8:1$014hDgIDoj5pTkVO$a208f1c33cb90dcbb05039d3e89e3241fd15e7d249c8ae230ce5d337c82b18cff588dd3de71944806a85c6b2c0af4387ba4493b485d15e22884a3d8164692b46'),(29,'user3','user3','user3@user3.com',NULL,NULL,NULL,NULL,NULL,'5fce22ac-2b59-4033-8f2f-ece5e4b84893',NULL,'2025-10-13','no','scrypt:32768:8:1$UzRa8qpJ85mXuXaO$1c46c041666bcb34c143ab5ad10c6a46a20d03e2f8d9d72adb67821e2163f4363baf6a7def6d495a9735a6ac0306c0c56461258da6e7e6d423d7e73baddbdc71');
/*!40000 ALTER TABLE `user` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-15  8:40:49
