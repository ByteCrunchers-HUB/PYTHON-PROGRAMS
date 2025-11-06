#include <iostream>
#include <mysql/mysql.h>

using namespace std;

int main() {
    try {
        sql::mysql::MySQL_Driver *driver = sql::mysql::get_mysql_driver_instance();
        unique_ptr<sql::Connection> con(driver->connect("tcp://127.0.0.1:3306", "root", "root"));
        con->setSchema("your_database");
        cout << "Connected to MySQL successfully!" << endl;
    } catch (sql::SQLException &e) {
        cerr << "Error: " << e.what() << endl;
    }
    return 0;
}
