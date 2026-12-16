export interface City {
  id: number;
  name: string;
}

export interface Neighborhood {
  id: number;
  name: string;
  cityId: number;
}
