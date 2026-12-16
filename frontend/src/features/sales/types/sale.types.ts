export interface Sale {
  id: number;
  clientId: number;
  total: number;
  observationStatus?: string | null;
  createdAt: string;
}
