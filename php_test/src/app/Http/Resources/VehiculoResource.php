<?php

namespace App\Http\Resources;

use Illuminate\Http\Request;
use Illuminate\Http\Resources\Json\JsonResource;

class VehiculoResource extends JsonResource
{
  /**
   * Transform the resource into an array.
   *
   * @return array<string, mixed>
   */
  public function toArray(Request $request): array
  {
    return [
      'id' => $this->id,
      'modelo' => $this->modelo,
      'marca_id' => $this->marca_id,
      'marca' => new MarcaVehiculoResource($this->whenLoaded('marca')),
      'numero_puertas' => $this->numero_puertas,
      'color' => $this->color,
      'created_at' => $this->created_at?->format('Y-m-d H:i:s'),
      'updated_at' => $this->updated_at?->format('Y-m-d H:i:s'),
      'propietarios' => PersonaResource::collection($this->whenLoaded('propietarios')),
    ];
  }
}
