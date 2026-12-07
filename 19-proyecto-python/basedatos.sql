SET NAMES utf8mb4;

-- =====================================================================
-- master_python: usuarios SENA, administrativos, regionales y programas
-- Se puede ejecutar completo en HeidiSQL (F9) y repetir sin duplicar datos.
-- =====================================================================
CREATE DATABASE IF NOT EXISTS master_python;
USE master_python;

-- ---------------------------------------------------------------------
-- TABLAS ORIGINALES
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS usuarios(
    id          INT(25) AUTO_INCREMENT NOT NULL,
    nombre      VARCHAR(100),
    apellidos   VARCHAR(255),
    email       VARCHAR(255) NOT NULL,
    password    VARCHAR(255) NOT NULL,
    fecha       DATE NOT NULL,
    CONSTRAINT pk_usuarios PRIMARY KEY(id),
    CONSTRAINT uq_email UNIQUE(email)
) ENGINE=InnoDb;

CREATE TABLE IF NOT EXISTS notas(
    id          INT(25) AUTO_INCREMENT NOT NULL,
    usuario_id  INT(25) NOT NULL,
    titulo      VARCHAR(255) NOT NULL,
    descripcion MEDIUMTEXT,
    fecha       DATE NOT NULL,
    CONSTRAINT pk_notas PRIMARY KEY(id),
    CONSTRAINT fk_nota_usuario FOREIGN KEY(usuario_id) REFERENCES usuarios(id)
) ENGINE=InnoDb;

-- La tabla usuarios no tenía teléfono: se agrega si no existe
ALTER TABLE usuarios ADD COLUMN IF NOT EXISTS telefono VARCHAR(20) AFTER apellidos;

-- ---------------------------------------------------------------------
-- TABLAS NUEVAS
-- ---------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS administrativos(
    id          INT(25) AUTO_INCREMENT NOT NULL,
    nombre      VARCHAR(100) NOT NULL,
    apellidos   VARCHAR(255) NOT NULL,
    correo      VARCHAR(255) NOT NULL,
    rol         ENUM('Subdirector','Coordinador','Coordinador de programa','Instructor') NOT NULL,
    CONSTRAINT pk_administrativos PRIMARY KEY(id),
    CONSTRAINT uq_admin_correo UNIQUE(correo)
) ENGINE=InnoDb;

CREATE TABLE IF NOT EXISTS regionales(
    id          INT(25) AUTO_INCREMENT NOT NULL,
    nombre      VARCHAR(100) NOT NULL,
    ciudad      VARCHAR(100) NOT NULL,
    direccion   VARCHAR(255) NOT NULL,
    telefono    VARCHAR(20)  NOT NULL,
    CONSTRAINT pk_regionales PRIMARY KEY(id),
    CONSTRAINT uq_regional_nombre UNIQUE(nombre)
) ENGINE=InnoDb;

CREATE TABLE IF NOT EXISTS programas(
    id              INT(25) AUTO_INCREMENT NOT NULL,
    regional_id     INT(25) NOT NULL,
    nombre          VARCHAR(200) NOT NULL,
    nivel           VARCHAR(50)  NOT NULL DEFAULT 'Tecnólogo',
    duracion_meses  INT NOT NULL DEFAULT 24,
    CONSTRAINT pk_programas PRIMARY KEY(id),
    CONSTRAINT uq_programa_regional UNIQUE(regional_id, nombre),
    CONSTRAINT fk_programa_regional FOREIGN KEY(regional_id) REFERENCES regionales(id)
) ENGINE=InnoDb;

-- ---------------------------------------------------------------------
-- DATOS: 10 USUARIOS (correo @sena.edu.co)
-- Contraseña de ejemplo "Sena2026*" guardada como hash SHA-256.
-- Los teléfonos son de ejemplo: reemplázalos por los reales.
-- ---------------------------------------------------------------------
INSERT IGNORE INTO usuarios (nombre, apellidos, telefono, email, password, fecha) VALUES
 ('Laura',    'Martínez Ruiz',     '3101234501', 'laura.martinez@sena.edu.co',    SHA2('Sena2026*',256), CURDATE()),
 ('Andrés',   'Gómez Cerón',       '3101234502', 'andres.gomez@sena.edu.co',      SHA2('Sena2026*',256), CURDATE()),
 ('Camila',   'Rojas Valencia',    '3101234503', 'camila.rojas@sena.edu.co',      SHA2('Sena2026*',256), CURDATE()),
 ('Juan',     'Pérez Muñoz',       '3101234504', 'juan.perez@sena.edu.co',        SHA2('Sena2026*',256), CURDATE()),
 ('Valentina','Hernández Mora',    '3101234505', 'valentina.hernandez@sena.edu.co',SHA2('Sena2026*',256), CURDATE()),
 ('Sebastián','Ortiz Benavides',   '3101234506', 'sebastian.ortiz@sena.edu.co',   SHA2('Sena2026*',256), CURDATE()),
 ('Daniela',  'Castro Realpe',     '3101234507', 'daniela.castro@sena.edu.co',    SHA2('Sena2026*',256), CURDATE()),
 ('Mateo',    'Ramírez Salazar',   '3101234508', 'mateo.ramirez@sena.edu.co',     SHA2('Sena2026*',256), CURDATE()),
 ('Sofía',    'Delgado Paz',       '3101234509', 'sofia.delgado@sena.edu.co',     SHA2('Sena2026*',256), CURDATE()),
 ('Santiago', 'Cuéllar Mosquera',  '3101234510', 'santiago.cuellar@sena.edu.co',  SHA2('Sena2026*',256), CURDATE());

-- ---------------------------------------------------------------------
-- DATOS: ADMINISTRATIVOS
-- 1 subdirector, 1 coordinador, 3 coordinadores de programa, 10 instructores
-- ---------------------------------------------------------------------
INSERT IGNORE INTO administrativos (nombre, apellidos, correo, rol) VALUES
 ('Carlos',    'Bermúdez Arboleda', 'carlos.bermudez@sena.edu.co',  'Subdirector'),
 ('Marcela',   'Torres Quintero',   'marcela.torres@sena.edu.co',   'Coordinador'),
 ('Héctor',    'Sandoval Ibarra',   'hector.sandoval@sena.edu.co',  'Coordinador de programa'),
 ('Paola',     'Mejía Zúñiga',      'paola.mejia@sena.edu.co',      'Coordinador de programa'),
 ('Ricardo',   'Burbano Chamorro',  'ricardo.burbano@sena.edu.co',  'Coordinador de programa'),
 ('Natalia',   'Vargas Obando',     'natalia.vargas@sena.edu.co',   'Instructor'),
 ('Diego',     'Montenegro Ceballos','diego.montenegro@sena.edu.co','Instructor'),
 ('Liliana',   'Fernández Guzmán',  'liliana.fernandez@sena.edu.co','Instructor'),
 ('Jorge',     'Narváez Erazo',     'jorge.narvaez@sena.edu.co',    'Instructor'),
 ('Andrea',    'Cifuentes Lasso',   'andrea.cifuentes@sena.edu.co', 'Instructor'),
 ('Fabián',    'Caicedo Trochez',   'fabian.caicedo@sena.edu.co',   'Instructor'),
 ('Yesenia',   'Muñoz Dorado',      'yesenia.munoz@sena.edu.co',    'Instructor'),
 ('Óscar',     'Guerrero Pantoja',  'oscar.guerrero@sena.edu.co',   'Instructor'),
 ('Mónica',    'Rivera Ordóñez',    'monica.rivera@sena.edu.co',    'Instructor'),
 ('Wilson',    'Palacios Hurtado',  'wilson.palacios@sena.edu.co',  'Instructor');

-- ---------------------------------------------------------------------
-- DATOS: REGIONALES (Cauca, Valle y Nariño)
-- Direcciones y teléfonos de ejemplo: verifícalos con los datos oficiales.
-- ---------------------------------------------------------------------
INSERT IGNORE INTO regionales (nombre, ciudad, direccion, telefono) VALUES
 ('Cauca',  'Popayán', 'Carrera 9 # 71N-60, Popayán, Cauca',          '6028200001'),
 ('Valle',  'Cali',    'Calle 52 Norte # 2BN-10, Cali, Valle del Cauca','6028200002'),
 ('Nariño', 'Pasto',   'Carrera 22 # 12-30, Pasto, Nariño',           '6027200003');

-- ---------------------------------------------------------------------
-- DATOS: 4 PROGRAMAS TECNOLÓGICOS POR REGIONAL
-- ---------------------------------------------------------------------
INSERT IGNORE INTO programas (regional_id, nombre) VALUES
 ((SELECT id FROM regionales WHERE nombre='Cauca'),  'Análisis y Desarrollo de Software'),
 ((SELECT id FROM regionales WHERE nombre='Cauca'),  'Gestión de Redes de Datos'),
 ((SELECT id FROM regionales WHERE nombre='Cauca'),  'Producción Agropecuaria Ecológica'),
 ((SELECT id FROM regionales WHERE nombre='Cauca'),  'Gestión Empresarial'),

 ((SELECT id FROM regionales WHERE nombre='Valle'),  'Análisis y Desarrollo de Software'),
 ((SELECT id FROM regionales WHERE nombre='Valle'),  'Animación Digital'),
 ((SELECT id FROM regionales WHERE nombre='Valle'),  'Gestión Logística'),
 ((SELECT id FROM regionales WHERE nombre='Valle'),  'Mantenimiento Electromecánico Industrial'),

 ((SELECT id FROM regionales WHERE nombre='Nariño'), 'Análisis y Desarrollo de Software'),
 ((SELECT id FROM regionales WHERE nombre='Nariño'), 'Gestión Contable y Financiera'),
 ((SELECT id FROM regionales WHERE nombre='Nariño'), 'Guianza Turística'),
 ((SELECT id FROM regionales WHERE nombre='Nariño'), 'Producción Multimedia');

-- ---------------------------------------------------------------------
-- LLAVES PRIMARIAS
-- Ya vienen definidas en cada CREATE TABLE. Este bloque revisa las 5 tablas
-- y agrega la llave primaria (id) solo si alguna quedó sin ella, por lo que
-- se puede ejecutar varias veces sin error.
-- ---------------------------------------------------------------------
DELIMITER //
DROP PROCEDURE IF EXISTS pr_agregar_pk//
CREATE PROCEDURE pr_agregar_pk(IN p_tabla VARCHAR(64))
BEGIN
    IF NOT EXISTS (
        SELECT 1 FROM information_schema.table_constraints
        WHERE table_schema = DATABASE()
          AND table_name = p_tabla
          AND constraint_type = 'PRIMARY KEY'
    ) THEN
        SET @sql = CONCAT('ALTER TABLE `', p_tabla, '` ADD CONSTRAINT `pk_', p_tabla, '` PRIMARY KEY (id)');
        PREPARE stmt FROM @sql;
        EXECUTE stmt;
        DEALLOCATE PREPARE stmt;
    END IF;
END//
DELIMITER ;

CALL pr_agregar_pk('usuarios');
CALL pr_agregar_pk('notas');
CALL pr_agregar_pk('administrativos');
CALL pr_agregar_pk('regionales');
CALL pr_agregar_pk('programas');

DROP PROCEDURE IF EXISTS pr_agregar_pk;

-- Comprobar las llaves primarias existentes
SELECT table_name AS tabla, constraint_name AS llave, constraint_type AS tipo
FROM information_schema.table_constraints
WHERE table_schema = 'master_python' AND constraint_type = 'PRIMARY KEY'
ORDER BY table_name;

-- =====================================================================
-- RELACIONES ENTRE TABLAS
--   regionales 1 --- N programas              (ya existía: programas.regional_id)
--   regionales 1 --- N administrativos        (administrativos.regional_id)
--   programas  1 --- N administrativos        (programa que coordina un coordinador de programa)
--   programas  1 --- N usuarios               (programa en el que está cada usuario)
--   usuarios   1 --- N notas                  (ya existía: notas.usuario_id)
--   administrativos N --- N programas         (instructores que dictan programas, tabla instructor_programa)
-- Se puede ejecutar varias veces sin error.
-- =====================================================================

-- ---------- Columnas nuevas (llaves foráneas) ----------
ALTER TABLE usuarios        ADD COLUMN IF NOT EXISTS programa_id INT(25) NULL;
ALTER TABLE administrativos ADD COLUMN IF NOT EXISTS regional_id INT(25) NULL;
ALTER TABLE administrativos ADD COLUMN IF NOT EXISTS programa_id INT(25) NULL;

-- ---------- Tabla intermedia: instructores N a N programas ----------
CREATE TABLE IF NOT EXISTS instructor_programa(
    administrativo_id INT(25) NOT NULL,
    programa_id       INT(25) NOT NULL,
    CONSTRAINT pk_instructor_programa PRIMARY KEY(administrativo_id, programa_id),
    CONSTRAINT fk_ip_administrativo FOREIGN KEY(administrativo_id) REFERENCES administrativos(id) ON DELETE CASCADE,
    CONSTRAINT fk_ip_programa       FOREIGN KEY(programa_id)       REFERENCES programas(id)       ON DELETE CASCADE
) ENGINE=InnoDb;

-- ---------- Llaves foráneas ----------
ALTER TABLE usuarios
    ADD CONSTRAINT fk_usuario_programa FOREIGN KEY IF NOT EXISTS (programa_id)
    REFERENCES programas(id) ON DELETE SET NULL ON UPDATE CASCADE;

ALTER TABLE administrativos
    ADD CONSTRAINT fk_admin_regional FOREIGN KEY IF NOT EXISTS (regional_id)
    REFERENCES regionales(id) ON DELETE SET NULL ON UPDATE CASCADE;

ALTER TABLE administrativos
    ADD CONSTRAINT fk_admin_programa FOREIGN KEY IF NOT EXISTS (programa_id)
    REFERENCES programas(id) ON DELETE SET NULL ON UPDATE CASCADE;

-- ---------- Datos: regional de cada administrativo ----------
UPDATE administrativos SET regional_id = (SELECT id FROM regionales WHERE nombre='Cauca')
WHERE correo IN ('carlos.bermudez@sena.edu.co','marcela.torres@sena.edu.co','hector.sandoval@sena.edu.co',
                 'natalia.vargas@sena.edu.co','diego.montenegro@sena.edu.co','liliana.fernandez@sena.edu.co','jorge.narvaez@sena.edu.co');

UPDATE administrativos SET regional_id = (SELECT id FROM regionales WHERE nombre='Valle')
WHERE correo IN ('paola.mejia@sena.edu.co','andrea.cifuentes@sena.edu.co','fabian.caicedo@sena.edu.co','yesenia.munoz@sena.edu.co');

UPDATE administrativos SET regional_id = (SELECT id FROM regionales WHERE nombre='Nariño')
WHERE correo IN ('ricardo.burbano@sena.edu.co','oscar.guerrero@sena.edu.co','monica.rivera@sena.edu.co','wilson.palacios@sena.edu.co');

-- ---------- Datos: programa que coordina cada coordinador de programa ----------
UPDATE administrativos a
INNER JOIN (
    SELECT 'hector.sandoval@sena.edu.co' AS correo, 'Cauca'  AS regional, 'Análisis y Desarrollo de Software' AS programa
    UNION ALL SELECT 'paola.mejia@sena.edu.co',     'Valle',  'Análisis y Desarrollo de Software'
    UNION ALL SELECT 'ricardo.burbano@sena.edu.co', 'Nariño', 'Análisis y Desarrollo de Software'
) m ON m.correo = a.correo
INNER JOIN regionales r ON r.nombre = m.regional
INNER JOIN programas  p ON p.regional_id = r.id AND p.nombre = m.programa
SET a.programa_id = p.id;

-- ---------- Datos: programa de cada usuario ----------
UPDATE usuarios u
INNER JOIN (
    SELECT 'laura.martinez@sena.edu.co' AS email, 'Cauca' AS regional, 'Análisis y Desarrollo de Software' AS programa
    UNION ALL SELECT 'andres.gomez@sena.edu.co',        'Cauca',  'Gestión de Redes de Datos'
    UNION ALL SELECT 'camila.rojas@sena.edu.co',        'Cauca',  'Gestión Empresarial'
    UNION ALL SELECT 'juan.perez@sena.edu.co',          'Valle',  'Análisis y Desarrollo de Software'
    UNION ALL SELECT 'valentina.hernandez@sena.edu.co', 'Valle',  'Animación Digital'
    UNION ALL SELECT 'sebastian.ortiz@sena.edu.co',     'Valle',  'Gestión Logística'
    UNION ALL SELECT 'daniela.castro@sena.edu.co',      'Nariño', 'Análisis y Desarrollo de Software'
    UNION ALL SELECT 'mateo.ramirez@sena.edu.co',       'Nariño', 'Gestión Contable y Financiera'
    UNION ALL SELECT 'sofia.delgado@sena.edu.co',       'Nariño', 'Guianza Turística'
    UNION ALL SELECT 'santiago.cuellar@sena.edu.co',    'Nariño', 'Producción Multimedia'
) m ON m.email = u.email
INNER JOIN regionales r ON r.nombre = m.regional
INNER JOIN programas  p ON p.regional_id = r.id AND p.nombre = m.programa
SET u.programa_id = p.id;

-- ---------- Datos: programas que dicta cada instructor ----------
INSERT IGNORE INTO instructor_programa (administrativo_id, programa_id)
SELECT a.id, p.id
FROM (
    SELECT 'natalia.vargas@sena.edu.co' AS correo, 'Cauca' AS regional, 'Análisis y Desarrollo de Software' AS programa
    UNION ALL SELECT 'natalia.vargas@sena.edu.co',      'Cauca',  'Gestión de Redes de Datos'
    UNION ALL SELECT 'diego.montenegro@sena.edu.co',    'Cauca',  'Gestión de Redes de Datos'
    UNION ALL SELECT 'liliana.fernandez@sena.edu.co',   'Cauca',  'Producción Agropecuaria Ecológica'
    UNION ALL SELECT 'jorge.narvaez@sena.edu.co',       'Cauca',  'Gestión Empresarial'
    UNION ALL SELECT 'andrea.cifuentes@sena.edu.co',    'Valle',  'Análisis y Desarrollo de Software'
    UNION ALL SELECT 'fabian.caicedo@sena.edu.co',      'Valle',  'Animación Digital'
    UNION ALL SELECT 'yesenia.munoz@sena.edu.co',       'Valle',  'Gestión Logística'
    UNION ALL SELECT 'yesenia.munoz@sena.edu.co',       'Valle',  'Mantenimiento Electromecánico Industrial'
    UNION ALL SELECT 'oscar.guerrero@sena.edu.co',      'Nariño', 'Análisis y Desarrollo de Software'
    UNION ALL SELECT 'monica.rivera@sena.edu.co',       'Nariño', 'Gestión Contable y Financiera'
    UNION ALL SELECT 'wilson.palacios@sena.edu.co',     'Nariño', 'Guianza Turística'
) m
INNER JOIN administrativos a ON a.correo = m.correo
INNER JOIN regionales r      ON r.nombre = m.regional
INNER JOIN programas p       ON p.regional_id = r.id AND p.nombre = m.programa;

-- ---------- Notas de ejemplo para probar la relación usuarios -> notas ----------
INSERT INTO notas (usuario_id, titulo, descripcion, fecha)
SELECT u.id, 'Primera nota', CONCAT('Nota de ejemplo de ', u.nombre), CURDATE()
FROM usuarios u
WHERE u.email IN ('laura.martinez@sena.edu.co','juan.perez@sena.edu.co')
  AND NOT EXISTS (SELECT 1 FROM notas n WHERE n.usuario_id = u.id);

-- ---------- Consultas que usan las relaciones ----------
-- Usuarios con su programa y regional
SELECT CONCAT(u.nombre,' ',u.apellidos) AS usuario, p.nombre AS programa, r.nombre AS regional
FROM usuarios u
LEFT JOIN programas  p ON p.id = u.programa_id
LEFT JOIN regionales r ON r.id = p.regional_id
ORDER BY r.nombre, u.apellidos;

-- Administrativos con su regional y el programa que coordinan
SELECT CONCAT(a.nombre,' ',a.apellidos) AS administrativo, a.rol, r.nombre AS regional, p.nombre AS programa_coordinado
FROM administrativos a
LEFT JOIN regionales r ON r.id = a.regional_id
LEFT JOIN programas  p ON p.id = a.programa_id
ORDER BY FIELD(a.rol,'Subdirector','Coordinador','Coordinador de programa','Instructor'), r.nombre;

-- Instructores y los programas que dictan
SELECT CONCAT(a.nombre,' ',a.apellidos) AS instructor, r.nombre AS regional, p.nombre AS programa
FROM instructor_programa ip
INNER JOIN administrativos a ON a.id = ip.administrativo_id
INNER JOIN programas p       ON p.id = ip.programa_id
INNER JOIN regionales r      ON r.id = p.regional_id
ORDER BY r.nombre, p.nombre, instructor;

-- Resumen por regional: programas, usuarios, administrativos
SELECT r.nombre AS regional,
       COUNT(DISTINCT p.id) AS programas,
       COUNT(DISTINCT u.id) AS usuarios,
       COUNT(DISTINCT a.id) AS administrativos
FROM regionales r
LEFT JOIN programas p        ON p.regional_id = r.id
LEFT JOIN usuarios u         ON u.programa_id = p.id
LEFT JOIN administrativos a  ON a.regional_id = r.id
GROUP BY r.id, r.nombre;

-- Listar las llaves foráneas creadas
SELECT table_name AS tabla, column_name AS columna,
       referenced_table_name AS referencia, constraint_name AS llave
FROM information_schema.key_column_usage
WHERE table_schema = 'master_python' AND referenced_table_name IS NOT NULL
ORDER BY table_name;

-- ---------------------------------------------------------------------
-- VERIFICACIÓN
-- ---------------------------------------------------------------------
SELECT id, nombre, apellidos, telefono, email FROM usuarios;

SELECT rol, COUNT(*) AS cantidad FROM administrativos GROUP BY rol;

SELECT * FROM regionales;

SELECT r.nombre AS regional, p.nombre AS programa, p.nivel
FROM programas p
INNER JOIN regionales r ON r.id = p.regional_id
ORDER BY r.nombre, p.nombre;
-- =====================================================================
-- master_python: autoevaluación para aprendices, administrativos y egresados
-- Ejecutar DESPUÉS de importar master_python_sena.sql
-- (phpMyAdmin > pestaña SQL o Importar). Se puede repetir sin duplicar datos.
-- =====================================================================
USE master_python;

-- Tipo de usuario: define qué autoevaluación le corresponde
ALTER TABLE usuarios
    ADD COLUMN IF NOT EXISTS tipo_usuario ENUM('Aprendiz','Administrativo','Egresado')
    NOT NULL DEFAULT 'Aprendiz';

-- Preguntas de cada autoevaluación
CREATE TABLE IF NOT EXISTS preguntas_autoevaluacion(
    id        INT(25) AUTO_INCREMENT NOT NULL,
    tipo      ENUM('Aprendiz','Administrativo','Egresado') NOT NULL,
    pregunta  VARCHAR(200) NOT NULL,
    CONSTRAINT pk_preguntas_autoevaluacion PRIMARY KEY(id),
    CONSTRAINT uq_pregunta_tipo UNIQUE(tipo, pregunta)
) ENGINE=InnoDb;

-- Cada vez que un usuario hace una autoevaluación
CREATE TABLE IF NOT EXISTS autoevaluaciones(
    id          INT(25) AUTO_INCREMENT NOT NULL,
    usuario_id  INT(25) NOT NULL,
    tipo        ENUM('Aprendiz','Administrativo','Egresado') NOT NULL,
    fecha       DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    promedio    DECIMAL(3,2) NOT NULL,
    comentario  TEXT NULL,
    CONSTRAINT pk_autoevaluaciones PRIMARY KEY(id),
    CONSTRAINT fk_autoeval_usuario FOREIGN KEY(usuario_id)
        REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDb;

-- Respuesta (1 a 5) a cada pregunta
CREATE TABLE IF NOT EXISTS autoevaluacion_respuestas(
    id                 INT(25) AUTO_INCREMENT NOT NULL,
    autoevaluacion_id  INT(25) NOT NULL,
    pregunta_id        INT(25) NOT NULL,
    puntaje            TINYINT NOT NULL,
    CONSTRAINT pk_autoeval_respuestas PRIMARY KEY(id),
    CONSTRAINT uq_respuesta UNIQUE(autoevaluacion_id, pregunta_id),
    CONSTRAINT ck_puntaje CHECK (puntaje BETWEEN 1 AND 5),
    CONSTRAINT fk_resp_autoeval  FOREIGN KEY(autoevaluacion_id)
        REFERENCES autoevaluaciones(id) ON DELETE CASCADE,
    CONSTRAINT fk_resp_pregunta  FOREIGN KEY(pregunta_id)
        REFERENCES preguntas_autoevaluacion(id)
) ENGINE=InnoDb;

-- Preguntas de ejemplo (puedes cambiarlas por las oficiales)
INSERT IGNORE INTO preguntas_autoevaluacion (tipo, pregunta) VALUES
 ('Aprendiz', 'Conozco los resultados de aprendizaje de mi programa de formación'),
 ('Aprendiz', 'Los instructores explican los contenidos con claridad'),
 ('Aprendiz', 'Los ambientes y equipos son adecuados para mi formación'),
 ('Aprendiz', 'Recibo apoyo y bienestar durante mi proceso de formación'),
 ('Aprendiz', 'Tengo acceso a biblioteca y recursos digitales cuando los necesito'),

 ('Administrativo', 'Los procesos de mi área están documentados y actualizados'),
 ('Administrativo', 'Mi área entrega a tiempo la información de calidad'),
 ('Administrativo', 'Cuento con los recursos necesarios para cumplir mis funciones'),
 ('Administrativo', 'Se hace seguimiento periódico a los indicadores del programa'),
 ('Administrativo', 'Hay comunicación oportuna entre las áreas del centro'),

 ('Egresado', 'La formación recibida se relaciona con mi trabajo actual'),
 ('Egresado', 'Las competencias adquiridas me sirvieron para emplearme o emprender'),
 ('Egresado', 'Recomendaría mi programa de formación a otras personas'),
 ('Egresado', 'El SENA mantiene contacto conmigo después de graduarme'),
 ('Egresado', 'Me siento preparado para seguir capacitándome');

-- Verificación
SELECT tipo, COUNT(*) AS preguntas FROM preguntas_autoevaluacion GROUP BY tipo;


-- =====================================================================
-- PARTE 3: ASEGURAMIENTO DE LA CALIDAD (base registrocalificado_fin
-- integrada en master_python) + lo escrito a mano en los apuntes.
-- Se puede ejecutar varias veces sin duplicar datos.
-- =====================================================================
USE master_python;

-- ---- Tablas de base_datos.sql (registrocalificado_fin) -----------------
CREATE TABLE IF NOT EXISTS regional (
  idRegional INT AUTO_INCREMENT PRIMARY KEY,
  nombreRegional VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS municipio (
  idMunicipio INT AUTO_INCREMENT PRIMARY KEY,
  nombreMunicipio VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS centroformacion (
  idCentro INT AUTO_INCREMENT PRIMARY KEY,
  nombreCentro VARCHAR(150) NOT NULL,
  direccion VARCHAR(200) NULL,
  telefono VARCHAR(20) NULL,
  idRegional_FK INT NOT NULL,
  idMunicipio_FK INT NOT NULL,
  FOREIGN KEY (idRegional_FK) REFERENCES regional(idRegional),
  FOREIGN KEY (idMunicipio_FK) REFERENCES municipio(idMunicipio)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS condicion (
  idCondicion INT AUTO_INCREMENT PRIMARY KEY,
  nombreCondicion VARCHAR(150) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS direcciongeneral (
  idDirecciongeneral INT AUTO_INCREMENT PRIMARY KEY,
  nombrePrincipal VARCHAR(200) NOT NULL,
  idRegional_FK INT NULL,
  FOREIGN KEY (idRegional_FK) REFERENCES regional(idRegional)
) ENGINE=InnoDB;

-- programa: se agrega "codigo" (Código programa de formación, de los apuntes)
CREATE TABLE IF NOT EXISTS programa (
  idPrograma INT AUTO_INCREMENT PRIMARY KEY,
  codigo VARCHAR(30) NULL,
  nombrePrograma VARCHAR(200) NOT NULL,
  nivel VARCHAR(50) NOT NULL DEFAULT 'Tecnólogo',
  modalidad VARCHAR(50) NOT NULL DEFAULT 'Presencial',
  duracion INT NOT NULL DEFAULT 1,
  idCentro_FK INT NULL,
  UNIQUE KEY uq_programa_codigo (codigo),
  FOREIGN KEY (idCentro_FK) REFERENCES centroformacion(idCentro)
) ENGINE=InnoDB;
ALTER TABLE programa ADD COLUMN IF NOT EXISTS codigo VARCHAR(30) NULL AFTER idPrograma;

-- Registro calificado: 7 años; las fechas se CALCULAN desde la fecha de inicio
CREATE TABLE IF NOT EXISTS registro_calificado (
  idRegistro INT AUTO_INCREMENT PRIMARY KEY,
  idPrograma_FK INT NOT NULL,
  idCentro_FK INT NOT NULL,
  fecha_inicio DATE NOT NULL,
  fecha_final DATE NOT NULL,
  fecha_renovacion DATE NOT NULL,
  fecha_autoevaluacion_1 DATE NOT NULL,   -- 367 días
  fecha_autoevaluacion_2 DATE NOT NULL,   -- 2,5 años
  fecha_autoevaluacion_3 DATE NOT NULL,   -- 5 años
  estado ENUM('Vigente','Renovado','Vencido') NOT NULL DEFAULT 'Vigente',
  idRegistroAnterior_FK INT NULL,
  creado_por INT NULL,
  FOREIGN KEY (idPrograma_FK) REFERENCES programa(idPrograma),
  FOREIGN KEY (idCentro_FK) REFERENCES centroformacion(idCentro),
  FOREIGN KEY (idRegistroAnterior_FK) REFERENCES registro_calificado(idRegistro),
  FOREIGN KEY (creado_por) REFERENCES usuarios(id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- evaluacion = autoevaluación creada a partir de un registro calificado
CREATE TABLE IF NOT EXISTS evaluacion (
  idEvaluacion INT AUTO_INCREMENT PRIMARY KEY,
  estadoEvaluacion ENUM('En Proceso','Finalizada','Cancelada') NOT NULL,
  fecha_creacion DATE NOT NULL,
  idPrograma_FK INT NOT NULL,
  idCentro_FK INT NOT NULL,
  idRegistro_FK INT NULL,
  FOREIGN KEY (idPrograma_FK) REFERENCES programa(idPrograma),
  FOREIGN KEY (idCentro_FK) REFERENCES centroformacion(idCentro),
  FOREIGN KEY (idRegistro_FK) REFERENCES registro_calificado(idRegistro)
) ENGINE=InnoDB;
ALTER TABLE evaluacion ADD COLUMN IF NOT EXISTS idRegistro_FK INT NULL;

CREATE TABLE IF NOT EXISTS items (
  idItem INT AUTO_INCREMENT PRIMARY KEY,
  nombre_item VARCHAR(250) NOT NULL,
  idCondicion_FK INT NOT NULL,
  UNIQUE KEY uq_item (nombre_item, idCondicion_FK),
  FOREIGN KEY (idCondicion_FK) REFERENCES condicion(idCondicion)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS evaluacion_item (
  idEvaluacionItem INT AUTO_INCREMENT PRIMARY KEY,
  idEvaluacion_FK INT NOT NULL,
  idItem_FK INT NOT NULL,
  calificacion_promedio DECIMAL(3,2) NOT NULL,
  porcentaje DECIMAL(5,2) NOT NULL,
  cantidad_evaluadores INT NOT NULL,
  observacion VARCHAR(500) NULL,
  UNIQUE KEY uq_eval_item (idEvaluacion_FK, idItem_FK),
  FOREIGN KEY (idEvaluacion_FK) REFERENCES evaluacion(idEvaluacion),
  FOREIGN KEY (idItem_FK) REFERENCES items(idItem)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS area (
  idArea INT AUTO_INCREMENT PRIMARY KEY,
  nombreArea VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS tipoevidencia (
  idTipoEvidencia INT AUTO_INCREMENT PRIMARY KEY,
  nombreTipo VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS usuario (
  idUsuario INT AUTO_INCREMENT PRIMARY KEY,
  nombres VARCHAR(100) NOT NULL,
  apellidos VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS usuario_area (
  idUsuario_Area INT AUTO_INCREMENT PRIMARY KEY,
  idUsuario_FK INT NOT NULL,
  idArea_FK INT NOT NULL,
  FOREIGN KEY (idUsuario_FK) REFERENCES usuario(idUsuario),
  FOREIGN KEY (idArea_FK) REFERENCES area(idArea)
) ENGINE=InnoDB;

-- evidencia: se agrega usuario_id (quien sube la evidencia, tabla usuarios del login)
CREATE TABLE IF NOT EXISTS evidencia (
  idEvidencia INT AUTO_INCREMENT PRIMARY KEY,
  idEvaluacionItem_FK INT NOT NULL,
  idItem_FK INT NOT NULL,
  idArea_FK INT NOT NULL,
  idTipoEvidencia_FK INT NOT NULL,
  nombre_archivo VARCHAR(150) NOT NULL,
  ruta_archivo VARCHAR(250) NOT NULL,
  fecha_carga DATE NOT NULL,
  idUsuario_Area_FK INT NULL,
  usuario_id INT NULL,
  descripcion VARCHAR(500) NOT NULL,
  FOREIGN KEY (idEvaluacionItem_FK) REFERENCES evaluacion_item(idEvaluacionItem),
  FOREIGN KEY (idItem_FK) REFERENCES items(idItem),
  FOREIGN KEY (idArea_FK) REFERENCES area(idArea),
  FOREIGN KEY (idTipoEvidencia_FK) REFERENCES tipoevidencia(idTipoEvidencia),
  FOREIGN KEY (idUsuario_Area_FK) REFERENCES usuario_area(idUsuario_Area),
  FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE SET NULL
) ENGINE=InnoDB;
ALTER TABLE evidencia ADD COLUMN IF NOT EXISTS usuario_id INT NULL;

-- ---- Tablas nuevas (apuntes escritos a mano) ---------------------------
-- "Se puede entrar por uno de los roles": un usuario puede tener varios roles
CREATE TABLE IF NOT EXISTS usuario_rol_calidad (
  id INT AUTO_INCREMENT PRIMARY KEY,
  usuario_id INT NOT NULL,
  rol ENUM('Aseguramiento Nacional','Aseguramiento Regional','Evaluador') NOT NULL,
  UNIQUE KEY uq_usuario_rol (usuario_id, rol),
  FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- "Que se pueda asignar el evaluador"
CREATE TABLE IF NOT EXISTS asignacion_evaluador (
  id INT AUTO_INCREMENT PRIMARY KEY,
  idEvaluacion_FK INT NOT NULL,
  usuario_id INT NOT NULL,
  fecha_asignacion DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_asignacion (idEvaluacion_FK, usuario_id),
  FOREIGN KEY (idEvaluacion_FK) REFERENCES evaluacion(idEvaluacion),
  FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- Calificación de cada evaluador por ítem (de aquí sale el promedio)
CREATE TABLE IF NOT EXISTS calificacion_evaluador (
  id INT AUTO_INCREMENT PRIMARY KEY,
  idEvaluacionItem_FK INT NOT NULL,
  usuario_id INT NOT NULL,
  calificacion TINYINT NOT NULL,
  observacion VARCHAR(500) NULL,
  fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  UNIQUE KEY uq_calif (idEvaluacionItem_FK, usuario_id),
  CONSTRAINT ck_calif CHECK (calificacion BETWEEN 1 AND 5),
  FOREIGN KEY (idEvaluacionItem_FK) REFERENCES evaluacion_item(idEvaluacionItem),
  FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ---- Datos iniciales ---------------------------------------------------
INSERT INTO regional (nombreRegional)
  SELECT 'Regional Cauca' WHERE NOT EXISTS (SELECT 1 FROM regional);
INSERT INTO municipio (nombreMunicipio)
  SELECT 'Popayán' WHERE NOT EXISTS (SELECT 1 FROM municipio);
-- "1 solo centro"
INSERT INTO centroformacion (nombreCentro, idRegional_FK, idMunicipio_FK)
  SELECT 'Centro Agropecuario', (SELECT MIN(idRegional) FROM regional),
         (SELECT MIN(idMunicipio) FROM municipio)
  WHERE NOT EXISTS (SELECT 1 FROM centroformacion);

INSERT INTO area (nombreArea)
  SELECT v.n FROM (SELECT 'Académica' n UNION SELECT 'Bienestar' UNION
                   SELECT 'Infraestructura' UNION SELECT 'Calidad') v
  WHERE NOT EXISTS (SELECT 1 FROM area);
INSERT INTO tipoevidencia (nombreTipo)
  SELECT v.n FROM (SELECT 'Documento' n UNION SELECT 'Imagen' UNION
                   SELECT 'Acta' UNION SELECT 'Video' UNION SELECT 'Otro') v
  WHERE NOT EXISTS (SELECT 1 FROM tipoevidencia);

-- Condiciones de calidad de programa (9) con ítems de ejemplo
INSERT INTO condicion (nombreCondicion)
  SELECT v.n FROM (
    SELECT 'Denominación' n UNION SELECT 'Justificación' UNION
    SELECT 'Aspectos curriculares' UNION SELECT 'Organización de actividades académicas' UNION
    SELECT 'Investigación, innovación y creación' UNION SELECT 'Relación con el sector externo' UNION
    SELECT 'Profesores' UNION SELECT 'Medios educativos' UNION
    SELECT 'Infraestructura física y tecnológica') v
  WHERE NOT EXISTS (SELECT 1 FROM condicion);

INSERT IGNORE INTO items (nombre_item, idCondicion_FK)
  SELECT v.item, c.idCondicion
  FROM (
    SELECT 'Denominación' cond, 'El nombre del programa corresponde a su contenido y nivel' item UNION
    SELECT 'Denominación', 'El nombre es coherente con el perfil de egreso' UNION
    SELECT 'Justificación', 'El programa responde a necesidades del sector productivo' UNION
    SELECT 'Justificación', 'Existe estudio de pertinencia actualizado' UNION
    SELECT 'Aspectos curriculares', 'Los resultados de aprendizaje están definidos y documentados' UNION
    SELECT 'Aspectos curriculares', 'El plan de estudios es coherente con la modalidad' UNION
    SELECT 'Organización de actividades académicas', 'Las actividades académicas están planificadas por fase' UNION
    SELECT 'Organización de actividades académicas', 'Se hace seguimiento al cumplimiento de la programación' UNION
    SELECT 'Investigación, innovación y creación', 'Existen proyectos de innovación asociados al programa' UNION
    SELECT 'Investigación, innovación y creación', 'Los aprendices participan en semilleros o proyectos' UNION
    SELECT 'Relación con el sector externo', 'Hay convenios o alianzas con empresas del sector' UNION
    SELECT 'Relación con el sector externo', 'Se hace seguimiento a egresados' UNION
    SELECT 'Profesores', 'Los instructores tienen la formación y experiencia requeridas' UNION
    SELECT 'Profesores', 'Existe plan de cualificación de instructores' UNION
    SELECT 'Medios educativos', 'Se dispone de recursos bibliográficos y digitales' UNION
    SELECT 'Medios educativos', 'Los equipos y software son suficientes y actualizados' UNION
    SELECT 'Infraestructura física y tecnológica', 'Los ambientes de formación son adecuados' UNION
    SELECT 'Infraestructura física y tecnológica', 'Se cuenta con conectividad y soporte tecnológico'
  ) v
  INNER JOIN condicion c ON c.nombreCondicion = v.cond;

-- Programas de ejemplo (el código 228118 corresponde a ADSO; los demás son de prueba)
INSERT IGNORE INTO programa (codigo, nombrePrograma, nivel, modalidad, duracion, idCentro_FK)
VALUES ('228118', 'Análisis y Desarrollo de Software', 'Tecnólogo', 'Presencial', 2,
        (SELECT MIN(idCentro) FROM centroformacion)),
       ('EJ-0002', 'Producción Agropecuaria Ecológica (ejemplo)', 'Tecnólogo', 'A Distancia', 2,
        (SELECT MIN(idCentro) FROM centroformacion));

-- Usuarios de prueba para cada rol (contraseña de todos: Calidad2026)
INSERT IGNORE INTO usuarios (nombre, apellidos, email, password, fecha, tipo_usuario)
VALUES ('Nora',  'Nacional', 'calidad.nacional@sena.edu.co', SHA2('Calidad2026',256), CURDATE(), 'Administrativo'),
       ('Rafael','Regional', 'calidad.regional@sena.edu.co', SHA2('Calidad2026',256), CURDATE(), 'Administrativo'),
       ('Elena', 'Evaluadora','evaluador@sena.edu.co',        SHA2('Calidad2026',256), CURDATE(), 'Administrativo'),
       ('Todo',  'Roles',    'calidad.todos@sena.edu.co',    SHA2('Calidad2026',256), CURDATE(), 'Administrativo');

INSERT IGNORE INTO usuario_rol_calidad (usuario_id, rol)
SELECT u.id, r.rol FROM usuarios u
JOIN (SELECT 'calidad.nacional@sena.edu.co' correo, 'Aseguramiento Nacional' rol UNION
      SELECT 'calidad.regional@sena.edu.co', 'Aseguramiento Regional' UNION
      SELECT 'evaluador@sena.edu.co', 'Evaluador' UNION
      SELECT 'calidad.todos@sena.edu.co', 'Aseguramiento Nacional' UNION
      SELECT 'calidad.todos@sena.edu.co', 'Aseguramiento Regional' UNION
      SELECT 'calidad.todos@sena.edu.co', 'Evaluador') r
  ON r.correo = u.email;

-- Verificación
SELECT 'condiciones' tabla, COUNT(*) total FROM condicion
UNION SELECT 'items', COUNT(*) FROM items
UNION SELECT 'programas', COUNT(*) FROM programa
UNION SELECT 'roles asignados', COUNT(*) FROM usuario_rol_calidad;
