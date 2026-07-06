MERGE INTO transactions (id,owner,merchant,amount,status,created_at) KEY(id) VALUES
 (1001,'analista','Cafetería Central',12.50,'APROBADA',CURRENT_TIMESTAMP),
 (1002,'analista','Librería Campus',38.90,'APROBADA',CURRENT_TIMESTAMP),
 (2001,'auditor','Proveedor Demostración',105.00,'REVISIÓN',CURRENT_TIMESTAMP);
MERGE INTO audit_log (id,actor,action,detail,created_at) KEY(id) VALUES
 (1,'system','LAB_STARTED','Base de demostración inicializada',CURRENT_TIMESTAMP);
