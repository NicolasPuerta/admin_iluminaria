import { Card } from "@/components/ui";
import { useClients } from "../hooks/useClients";

export function ClientsPage() {
  const { clients, isLoading, error } = useClients();

  return (
    <div className="page">
      <h1>Clientes</h1>
      <Card>
        {isLoading && <p>Cargando clientes...</p>}
        {error && <p role="alert">{error}</p>}
        {!isLoading && !error && (
          <p>{clients.length} clientes registrados.</p>
        )}
      </Card>
    </div>
  );
}
