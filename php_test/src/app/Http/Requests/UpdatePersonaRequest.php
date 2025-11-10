<?php

namespace App\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Validation\Rule;

class UpdatePersonaRequest extends FormRequest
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
    $personaId = $this->route('persona');

    return [
      'nombre' => 'sometimes|required|string|max:255',
      'cedula' => [
        'sometimes',
        'required',
        'string',
        'max:255',
        Rule::unique('personas', 'cedula')->ignore($personaId),
      ],
    ];
  }

  /**
   * Get custom messages for validator errors.
   */
  public function messages(): array
  {
    return [
      'nombre.required' => 'El nombre es obligatorio.',
      'cedula.required' => 'La cédula es obligatoria.',
      'cedula.unique' => 'Esta cédula ya está registrada.',
    ];
  }
}
