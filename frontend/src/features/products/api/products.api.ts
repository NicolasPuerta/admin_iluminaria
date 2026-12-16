import { apiClient } from "@/lib/api-client";
import type { Product } from "../types/product.types";

export const productsApi = {
  list: () => apiClient.get<Product[]>("/products"),
  getById: (id: number) => apiClient.get<Product>(`/products/${id}`),
};
