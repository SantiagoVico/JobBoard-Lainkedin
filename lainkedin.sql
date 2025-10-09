-- MySQL dump 10.13  Distrib 8.0.43, for Linux (x86_64)
--
-- Host: localhost    Database: lainkedin
-- ------------------------------------------------------
-- Server version	8.0.43-0ubuntu0.24.04.2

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
  `skill` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`id_skill`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `SKILLS`
--

LOCK TABLES `SKILLS` WRITE;
/*!40000 ALTER TABLE `SKILLS` DISABLE KEYS */;
INSERT INTO `SKILLS` VALUES (1,'JavaScript'),(2,'Python'),(3,'Java'),(4,'SQL'),(5,'HTML'),(6,'CSS'),(7,'React'),(8,'Node.js'),(9,'Git'),(10,'AWS');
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
  `contract_TYPE` varchar(10) DEFAULT NULL,
  `checked` varchar(3) DEFAULT NULL,
  PRIMARY KEY (`id_adv`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `advertisement`
--

LOCK TABLES `advertisement` WRITE;
/*!40000 ALTER TABLE `advertisement` DISABLE KEYS */;
INSERT INTO `advertisement` VALUES (1,'Unchecked','2025-10-10','2025-10-09','Strasbourg',NULL,'fr',2,NULL,'JavaScript','Ingenieur',1,NULL,NULL,'CDI','No'),(2,'Checked','2025-10-10','2025-10-09','Strasbourg',NULL,'fg',5,NULL,'Java','Ingenieur',1,NULL,NULL,'CDI','yes');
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
  `visited` varchar(5) DEFAULT NULL,
  `email_sent` varchar(5) DEFAULT NULL,
  PRIMARY KEY (`id_jobapp`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `jobapp`
--

LOCK TABLES `jobapp` WRITE;
/*!40000 ALTER TABLE `jobapp` DISABLE KEYS */;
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
  `password` varchar(100) DEFAULT NULL,
  `skills` varchar(100) DEFAULT NULL,
  `start_date` date DEFAULT NULL,
  `contract_type` varchar(50) DEFAULT NULL,
  `job_wanted` varchar(50) DEFAULT NULL,
  `type_user` varchar(5) DEFAULT NULL,
  `public_id` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `user`
--

LOCK TABLES `user` WRITE;
/*!40000 ALTER TABLE `user` DISABLE KEYS */;
INSERT INTO `user` VALUES (1,'Corentin','Frappier','corentin.frappier@laposte.net','$2b$12$hh7s7ZQhm.LC.VJYSYc42O96vls.NXFX89N76Eez4OUZNib2aL3YS',NULL,NULL,NULL,NULL,'admin','6b1467de-590c-4169-9b1a-821eca6ad6fc'),(2,'Random','User','user@random.fr','$2b$12$R36YZhD8Mmm8m.mQTKc9jOjAB/ScuSiA4RMUMoEMoDGPNaCanniDy',NULL,NULL,NULL,NULL,NULL,'f694f82e-62f5-4311-aab4-0253e4d80db3'),(3,'Random','Company','random@company.fr','$2b$12$0O/Cf4mNt6o.6iiHAB/JPeIbthDXuXoZdrd4FYqIB0t/O/aMXBNAC',NULL,NULL,NULL,NULL,'comp','a08e6dcc-52ae-477b-aaf9-d0e1ddc5db09');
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

-- Dump completed on 2025-10-09  9:46:40
