from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class Query:
    table: str
    columns: list[str] = field(default_factory=lambda: ['*'])
    conditions: list[str] = field(default_factory=list)
    order: str | None = None
    limit: int | None = None

    def to_sql(self):
        sql = f"SELECT {', '.join(self.columns)} FROM {self.table}"

        if self.conditions:
            sql += " WHERE " + " AND ".join(self.conditions)

        if self.order:
            sql += f" ORDER BY {self.order}"

        if self.limit:
            sql += f" LIMIT {self.limit}"

        return sql + ";"


class QueryBuilder(ABC):

    @abstractmethod
    def select(self, *columns): pass

    @abstractmethod
    def from_table(self, table): pass

    @abstractmethod
    def where(self, condition): pass

    @abstractmethod
    def order_by(self, column): pass

    @abstractmethod
    def limit(self, n): pass

    @abstractmethod
    def build(self): pass


class SqlQueryBuilder(QueryBuilder):

    def __init__(self):
        self.columns = ['*']
        self.table = ''
        self.table_where = []
        self.order = None
        self.table_limit = None

    def select(self, *columns):
        self.columns = list(columns)
        return self

    def from_table(self, table):
        self.table = table
        return self

    def where(self, condition):
        self.table_where.append(condition)
        return self

    def order_by(self, column):
        self.order = column
        return self

    def limit(self, n):
        self.table_limit = n
        return self

    def build(self):
        return Query(self.table,self.columns,self.table_where,self.order,self.table_limit)


class QueryDirector:
    def active_users(self, builder):
        return (builder.select('id', 'name', 'email').from_table('users').where('is_active = TRUE').order_by('name').build())


if __name__ == '__main__':
    b = SqlQueryBuilder()
    print(b.from_table('products').build().to_sql())
    print(QueryDirector().active_users(b).to_sql())
