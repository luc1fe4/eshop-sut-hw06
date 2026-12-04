// Chạy suite trên DB cô lập rồi giữ backend/token cùng fixture cho Postman UI.
process.env.POSTMAN_SESSION='1';
require('./run-suite.cjs');
