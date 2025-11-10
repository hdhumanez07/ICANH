<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;

class UpdateVehiculoRequest extends FormRequest
{
  /**
   * Determine if the user is authorized to make this request.
   */
  public function authorize(): bool
  {
    return true;
  }

  /**
   * Get the validation rules that apply to the request.
   *
   * @return array<string, \Illuminate\Contracts\Validation\ValidationRule|array<mixed>|string>
   */
  public function rules(): array
  {
    return [
      'modelo' => 'sometimes|required|string|max:255',
      'marca_id' => 'sometimes|required|exists:marca_vehiculos,id',
      'numero_puertas' => 'sometimes|required|integer|min:1|max:10',
      'color' => 'sometimes|required|string|max:255',
    ];
  }

  /**
   * Get custom messages for validator errors.
   */
  public function messages(): array
  {
    return [
      'modelo.required' => 'El modelo es obligatorio.',
      'marca_id.required' => 'La marca es obligatoria.',
      'marca_id.exists' => 'La marca seleccionada no existe.',
      'numero_puertas.required' => 'El número de puertas es obligatorio.',
      'numero_puertas.integer' => 'El número de puertas debe ser un número entero.',
      'numero_puertas.min' => 'El número de puertas debe ser al menos 1.',
      'color.required' => 'El color es obligatorio.',
    ];
  }
}
