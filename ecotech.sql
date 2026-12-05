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

INSERT IGNORE INTO estados (id_est, nom_est) VALUES
(1, 'ACTIVO'),
(2, 'INACTIVO');

INSERT IGNORE INTO gerentes (id_ger, rut_ger, nom_ger, cor_ger, tel_ger, bon_ger, are_ger) VALUES
(1, '12345678-5', 'ANA ROJAS', 'ana.rojas@ecotech.cl', '+56911111111', 300000, 'OPERACIONES'),
(2, '15678432-K', 'LUIS PEREZ', 'luis.perez@ecotech.cl', '+56922222222', 250000, 'TECNOLOGIA');

INSERT IGNORE INTO departamentos (id_dep, nom_dep, id_ger) VALUES
(1, 'OPERACIONES', 1),
(2, 'TECNOLOGIA', 2);

INSERT IGNORE INTO empleados (id_emp, rut_emp, nom_emp, cor_emp, tel_emp, fec_emp, sal_emp, id_dep, id_est) VALUES
(1, '17456123-0', 'CARLA SOTO', 'carla.soto@ecotech.cl', '+56933333333', '2023-03-01', 850000, 1, 1),
(2, '18234567-9', 'PEDRO DIAZ', 'pedro.diaz@ecotech.cl', '+56944444444', '2024-01-15', 950000, 2, 1),
(3, '19876543-0', 'SOFIA MUNOZ', 'sofia.munoz@ecotech.cl', '+56955555555', '2024-06-10', 780000, 2, 1),
(4, '20345678-6', 'DIEGO TORRES', 'diego.torres@ecotech.cl', '+56966666666', '2022-08-20', 900000, 1, 1),
(5, '16543210-K', 'MARIA CASTRO', 'maria.castro@ecotech.cl', '+56977777777', '2021-11-05', 1100000, 1, 1),
(6, '21098765-7', 'JAVIER SILVA', 'javier.silva@ecotech.cl', '+56988888888', '2025-02-03', 720000, 2, 1),
(7, '17890123-0', 'VALENTINA REYES', 'valentina.reyes@ecotech.cl', '+56999999999', '2023-09-12', 830000, 1, 1),
(8, '19234876-5', 'MATIAS FUENTES', 'matias.fuentes@ecotech.cl', '+56912345678', '2024-04-22', 880000, 2, 1);

INSERT IGNORE INTO proyectos (id_pro, nom_pro, des_pro, fec_pro) VALUES
(1, 'PANELES SOLARES', 'INSTALACION DE PANELES EN OFICINAS', '2025-03-01'),
(2, 'RECICLAJE', 'PLAN DE RECICLAJE DE RESIDUOS', '2025-05-15');

INSERT IGNORE INTO asignaciones (id_asi, id_emp, id_pro, id_est) VALUES
(1, 1, 2, 2),
(2, 2, 1, 2),
(3, 3, 1, 1),
(4, 4, 2, 1),
(5, 5, 2, 1),
(6, 6, 1, 1),
(7, 7, 2, 1),
(8, 8, 1, 1);
