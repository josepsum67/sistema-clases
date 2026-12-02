CREATE DATABASE IF NOT EXISTS ecotech CHARACTER SET utf8mb4;
USE ecotech;

CREATE TABLE IF NOT EXISTS estados (
    id_est INT NOT NULL,
    nom_est VARCHAR(20) DEFAULT NULL,
    PRIMARY KEY (id_est)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS gerentes (
    id_ger INT NOT NULL,
    rut_ger VARCHAR(12) DEFAULT NULL,
    nom_ger VARCHAR(50) DEFAULT NULL,
    cor_ger VARCHAR(50) DEFAULT NULL,
    tel_ger VARCHAR(15) DEFAULT NULL,
    bon_ger INT DEFAULT NULL,
    are_ger VARCHAR(50) DEFAULT NULL,
    PRIMARY KEY (id_ger)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS departamentos (
    id_dep INT NOT NULL,
    nom_dep VARCHAR(50) DEFAULT NULL,
    id_ger INT DEFAULT NULL,
    PRIMARY KEY (id_dep),
    FOREIGN KEY (id_ger) REFERENCES gerentes (id_ger)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS empleados (
    id_emp INT NOT NULL,
    rut_emp VARCHAR(12) DEFAULT NULL,
    nom_emp VARCHAR(50) DEFAULT NULL,
    cor_emp VARCHAR(50) DEFAULT NULL,
    tel_emp VARCHAR(15) DEFAULT NULL,
    fec_emp VARCHAR(10) DEFAULT NULL,
    sal_emp INT DEFAULT NULL,
    id_dep INT DEFAULT NULL,
    id_est INT DEFAULT 1,
    PRIMARY KEY (id_emp),
    FOREIGN KEY (id_dep) REFERENCES departamentos (id_dep),
    FOREIGN KEY (id_est) REFERENCES estados (id_est)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS proyectos (
    id_pro INT NOT NULL,
    nom_pro VARCHAR(50) DEFAULT NULL,
    des_pro VARCHAR(100) DEFAULT NULL,
    fec_pro VARCHAR(10) DEFAULT NULL,
    PRIMARY KEY (id_pro)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS asignaciones (
    id_asi INT NOT NULL AUTO_INCREMENT,
    id_emp INT DEFAULT NULL,
    id_pro INT DEFAULT NULL,
    id_est INT DEFAULT NULL,
    PRIMARY KEY (id_asi),
    FOREIGN KEY (id_emp) REFERENCES empleados (id_emp),
    FOREIGN KEY (id_pro) REFERENCES proyectos (id_pro),
    FOREIGN KEY (id_est) REFERENCES estados (id_est)
) ENGINE=InnoDB;
