# frozen_string_literal: true

require 'minitest/autorun'
require 'open3'
require 'tmpdir'

ROOT = File.expand_path('..', __dir__)

class NewPostTest < Minitest::Test
  def test_creates_date_bundle_and_translation_sibling
    Dir.mktmpdir do |dir|
      _out, err, status = Open3.capture3(
        'ruby', 'scripts/new_post.rb', 'Meu Artigo de Matemática',
        '--date', '2027-03-15', '--english-title', 'My Math Article',
        '--content-dir', dir, chdir: ROOT
      )
      assert status.success?, err
      base = File.join(dir, '2027/03/15/meu-artigo-de-matematica')
      pt = File.read(File.join(base, 'index.md'))
      en = File.read(File.join(base, 'index.en.md'))
      assert_includes pt, 'translationKey = "meu-artigo-de-matematica"'
      assert_includes en, 'translationKey = "meu-artigo-de-matematica"'
      assert_includes en, 'slug = "my-math-article"'
      assert_includes pt, 'draft = true'
    end
  end

  def test_refuses_to_overwrite_existing_post
    Dir.mktmpdir do |dir|
      args = ['ruby', 'scripts/new_post.rb', 'Existing', '--date', '2027-03-15', '--content-dir', dir]
      _out, _err, first = Open3.capture3(*args, chdir: ROOT)
      _out, err, second = Open3.capture3(*args, chdir: ROOT)
      assert first.success?
      refute second.success?
      assert_includes err, 'já existe'
    end
  end
end
