---
title: "node-orm2: ORM for Node.js with MySQL, PostgreSQL and SQLite"
description: "An example of node-orm2, an object-relational mapper for Node.js: connect to MySQL, define a model with types and methods, then find and save records."
date: "2020-01-18T19:52:00+00:00"
updated: "2021-03-06T07:57:25+00:00"
categories: ["mysql", "db", "postgresql"]
tags: ["Node.js"]
image: "/blog/media/2020/11/nodejs.jpeg"
---

ORM Package for Node.js. Works with MySQL, PostgreSQL and SQLite.

```
var orm = require('orm');

orm.connect("mysql://username:password@host/database", function (err, db) {
    if (err) throw err;

    var Person = db.define('person', {
        name      : String,
        surname   : String,
        age       : Number,
        male      : Boolean,
        continent : [ 'Europe', 'America', 'Asia', 'Africa', 'Australia', 'Antartica' ], // ENUM type
        photo     : Buffer, // BLOB/BINARY
        data      : Object // JSON encoded
    }, {
        methods: {
            fullName: function () {
                return this.name + ' ' + this.surname;
            }
        },
        validations: {
            age: orm.validators.rangeNumber(18, undefined, 'under-age')
        }
    });

    Person.find({ surname: "Doe" }, function (err, people) {
        // SQL: "SELECT * FROM person WHERE surname = 'Doe'"

        console.log("People found: %d", people.length);
        console.log("First person: %s, age %d", people[0].fullName(), people[0].age);

        people[0].age = 16;
        people[0].save(function (err) {
            // err.msg = 'under-age';
        });
    });
});
```
