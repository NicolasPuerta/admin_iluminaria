import { Card } from "@/components/ui";

export function DashboardPage() {
  return (
    <div className="page">
      <h1>Dashboard</h1>
      <div className="grid">
        <Card title="Clientes">
          <p>Gestión de clientes y ubicaciones.</p>
        </Card>
        <Card title="Productos">
          <p>Catálogo de productos y referencias.</p>
        </Card>
        <Card title="Ventas">
          <p>Registro y seguimiento de ventas.</p>
        </Card>
      </div>
    </div>
  );
}
